---
name: subagent-driven-development
description: Use for an existing implementation plan when independent work packages benefit from delegated context, ownership, and review.
---

# Subagent-Driven Development

The coordinator owns the outcome the user needs. Give each contributor enough context to recognize when a local success would still leave the user stuck. Use [direct execution](../executing-plans/SKILL.md) for tightly coupled or small tasks.

## 1. Prepare the Workspace and Packages

1. Read the current plan, design and progress record. Trace a representative use from input to result. Where could every package pass while that use still fails?
2. Group work by independently verifiable outcomes. Keep a shared cause together when possible. When a handoff is essential, identify who will exercise the first combined result and which work depends on it. The coordinator can run that check.
3. Choose a workspace via [using-git-worktrees](../using-git-worktrees/SKILL.md). Follow the project's collaboration mode, staying on `main` in main-first repos unless isolation has a concrete benefit.

## 2. Dispatch Work Packages

Reuse completed work and check which packages each owner has agreed to handle. For [Herdr handoffs](../herdr-collaboration/SKILL.md), verify the recipient and confirm they have taken on the work. For unassigned packages that benefit from delegation, choose a [subagent by deliverable](../using-superpowers/references/role-selection.md). Give each implementer a [focused brief](implementer-prompt.md) covering the following points.

- **Outcome.** Explain who will use this result and how. Include the relevant evidence, what must keep working and how to verify the package. Pass along any observation from another package that would change the implementation or test.
- **Ownership.** Separate agent contexts share the checkout and Git index. Assign disjoint write sets for concurrent work. Serialize Git index, generated-file and integration steps.
- **Attribution.** Record `BASE` before committed work, or capture pre-dispatch diffs and untracked state for dirty worktrees.

For a document, give one writer ownership of the argument and voice for its genre and primary reader.

The [brief extractor](scripts/task-brief) (`bash scripts/task-brief PLAN_FILE TASK_NUMBER [OUTFILE]`) provides the plan header and selected task. Generate the brief where the recipient will read it. Relative Markdown links use that directory. Check the result against the latest plan and findings. Supply relevant phase constraints, dependencies and the part of overall acceptance that affects this task. On extraction failure a stale brief can remain. Re-extract successfully or prepare a fresh brief.

## 3. Act on Evidence During the Work

When a finding changes a shared assumption, the discoverer should flag it immediately with a concrete example. The coordinator traces affected packages, revisits earlier results that relied on it and updates the plan and briefs within scope. Confirm active owners received the correction. Bring changes to agreed goals, key design choices or authority back to the user. Continue independent work and use the harness's event wait mechanism when idle.

Suppose a report and its plot must come from the same run. Storage discovers that reruns reuse the experiment ID. Before exporters copy more plots, pass them one experiment with two different runs. Have the exporter and storage owner verify the selected run together. If the interface loses the run identity, resolve that dependency first. If only a caption is wrong, repair it locally.

Check sources for an investigation, or the attributable diff, outputs and artifacts for an implementation. Where independent judgment would affect acceptance, use [requesting-code-review](../requesting-code-review/SKILL.md) with the [package review brief](task-reviewer-prompt.md).

Group related blocking findings by cause. Return a local defect to its original implementer when available. Coordinate a shared repair across owners. Supply a reproducer or conflicting evidence and keep affected work open until verified through its callers. Use the [re-review brief](re-review-prompt.md) if a repair needs fresh judgment.

## 4. Integrate and Finish

1. Check the current plan against the user's agreed outcome. Run plan-level checks, including those after the last task, on the integrated result before final review. [Review the combined tests](../verification-before-completion/SKILL.md#review-test-coverage-across-the-change) for duplicated work and gaps between packages.
2. Resolve blockers. Report the outcome, key evidence and any deferred findings that affect the user. Pass these findings to the parent agent or PR author even when they are absent from the commit history.
3. If integration or worktree cleanup was requested, execute it via `finishing-a-development-branch`.

For optional artifacts, run `bash scripts/sdd-workspace` to locate the plan directory or `bash scripts/review-package` to capture a review diff. Run these helpers from the target checkout using the path to the installed script.
