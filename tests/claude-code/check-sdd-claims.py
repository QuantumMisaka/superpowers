"""Exercise SDD through its command line in disposable Git repositories."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import re
import subprocess
import sys
import unittest
from urllib.parse import unquote

ROOT, SCRIPTS = map(Path, sys.argv[1:])


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.repo = ROOT / self._testMethodName
        subprocess.run(["git", "init", "-q", self.repo], check=True)
        self.base = self.repo / ".superpowers/sdd"
        self.env = os.environ.copy()

    def invoke(self, *args, check=True):
        return subprocess.run(
            ["bash", SCRIPTS / args[0], *args[1:]], cwd=self.repo, env=self.env,
            text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            timeout=8 if check else 3, check=check,
        )

    def prepare(self, plan):
        self.invoke("task-brief", plan, "1")
        return self.invoke("sdd-workspace", plan).stdout.strip()

    def check_parallel(self):
        for run in range(3):
            plans = [f"{i}/reports/plan-{run}.md" for i in range(8)]
            for plan in plans:
                path = self.repo / plan
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"# Report\n\n### Task 1: Prepare\n\nSource: {plan}\n")
            with ThreadPoolExecutor(max_workers=16) as pool:
                results = list(pool.map(self.prepare, plans * 2))
            self.assertEqual(results[:8], results[8:])
            self.assertEqual(len(set(results)), len(plans))
            for plan, result in zip(plans, results):
                directory = Path(result)
                self.assertEqual((directory / "plan-path").read_text().strip(), plan)
                self.assertIn(f"Source: {plan}\n", (directory / "task-1-brief.md").read_text())

    def test_parallel(self):
        self.check_parallel()

    def test_without_hard_links(self):
        stub = self.repo / "ln"
        stub.write_text("#!/bin/sh\nexit 1\n")
        stub.chmod(0o755)
        self.env["PATH"] = f"{self.repo}{os.pathsep}{self.env['PATH']}"
        self.check_parallel()

    def test_brief_opens_the_same_sources_as_the_plan(self):
        docs = self.repo / "docs" / "release #2"
        docs.mkdir(parents=True)
        spec = docs.parent / "spec.md"
        spec.write_text("# Export\n")
        data = docs / "sample.csv"
        data.write_text("a,b\n")
        plan = docs / "plan.md"
        plan.write_text(
            "[Design](../spec.md#export) and [web](https://example.org/)\n"
            "### Task 1: Export\n"
            "Use [input](sample.csv) and keep `[literal](sample.csv)`.\n"
            "~~~md\n[example](sample.csv)\n~~~\n\n    [indented](sample.csv)\n"
        )
        default = Path(self.prepare(plan)) / "task-1-brief.md"
        custom = self.repo / "handover.md"
        self.invoke("task-brief", plan, "1", custom)
        for brief in (default, custom):
            text = brief.read_text()
            links = dict(re.findall(r"\[(\w+)\]\(([^)]+)\)", text))
            self.assertTrue(links["Design"].endswith("#export"))
            for label, source in (("Design", spec), ("input", data)):
                href = links[label].split("#")[0]
                self.assertNotRegex(href, r"^/|\s")
                self.assertTrue((brief.parent / unquote(href)).samefile(source))
            self.assertEqual(links["web"], "https://example.org/")
            for label in ("literal", "example", "indented"):
                self.assertEqual(links[label], "sample.csv")

    def test_brief_rebases_only_anchors_outside_the_brief(self):
        docs = self.repo / "docs" / "release #2"
        docs.mkdir(parents=True)
        plan = docs / "plan v1.md"
        plan.write_text(
            "# Plan\n\n"
            "See [Self](#task-1-export), [Other](#task-2-import), "
            "[Overall](#overall-check), and `[Code](#task-2-import)`.\n\n"
            "### Task 1: Export\n"
            "Check [Local](#local-notes) and [Ref](#task-2-import).\n"
            "#### Local Notes\n"
            "~~~md\n[Fenced](#task-2-import)\n~~~\n\n    [Indented](#task-2-import)\n\n"
            "### Task 2: Import\n"
            "Later step.\n\n"
            "## Overall Check\n"
            "Final check.\n"
        )
        default = Path(self.prepare(plan)) / "task-1-brief.md"
        custom = self.repo / "handover.md"
        same_dir = docs / "brief.md"
        self.invoke("task-brief", plan, "1", custom)
        self.invoke("task-brief", plan, "1", same_dir)
        for brief in (default, custom, same_dir):
            text = brief.read_text()
            links = dict(re.findall(r"\[(\w+)\]\(([^)]+)\)", text))
            self.assertEqual(links["Self"], "#task-1-export")
            self.assertEqual(links["Local"], "#local-notes")
            for label, fragment in (
                ("Other", "#task-2-import"),
                ("Overall", "#overall-check"),
                ("Ref", "#task-2-import"),
            ):
                href, got_fragment = links[label].split("#", 1)
                self.assertEqual(f"#{got_fragment}", fragment)
                self.assertNotRegex(href, r"^/|\s")
                self.assertTrue((brief.parent / unquote(href)).samefile(plan))
            for label in ("Code", "Fenced", "Indented"):
                self.assertEqual(links[label], "#task-2-import")

    def test_blocked_root(self):
        (self.repo / "plan.md").touch()
        (self.repo / ".superpowers").touch()
        result = self.invoke("sdd-workspace", "plan.md", check=False)
        self.assertEqual(result.returncode, 2)

    def test_collision_limit(self):
        (self.repo / "plans").mkdir()
        (self.repo / "plans/report.md").touch()
        for name in ["report", "report-plans"] + [f"report-plans-{i}" for i in range(2, 101)]:
            candidate = self.base / name
            candidate.mkdir(parents=True)
            (candidate / "plan-path").write_text("other/report.md\n")
        result = self.invoke("sdd-workspace", "plans/report.md", check=False)
        self.assertEqual(result.returncode, 2)
        self.assertFalse((self.base / "report-plans-101").exists())


if __name__ == "__main__":
    unittest.main(argv=sys.argv[:1])
