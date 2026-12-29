---
name: test-driven-development
description: Use when implementing or testing a behavior change, verifying a refactor, or deciding which checks a project should maintain.
---

# Test-Driven Development

Give developers fast feedback and leave maintainers a reliable way to catch important failures. A short development step can use a temporary probe. A lasting test earns its place through the behavior it protects.

## 1. Choose the Verification Path

Start with a consequence a user or caller would notice. Inspect the closest existing checks. **What wrong result could still pass them?** Reuse a check that already exposes the failure. Extend a case or fixture when possible. Add a separate test when it protects a distinct risk or needs a different setup to make the failure clear.

| Change | Useful evidence |
| --- | --- |
| Feature or bug fix | Exercise the relevant behavior at the nearest stable interface where success and failure are distinguishable. |
| Behavior-preserving refactor | Compare baseline and candidate on the same representative inputs and relevant tests. |
| Documentation or formatting | Check the rendered result, links and meaning as applicable. |
| Configuration | Exercise the behavior the consumer loads. Parser and schema checks cover metadata. |
| Agent instructions and skills | Follow [writing-skills](../writing-skills/SKILL.md) for structural checks and realistic decisions. |

## 2. Establish Sensitivity (RED)

For a feature or fix, show the expected failure before implementation. If work is already drafted, use the prior revision or an isolated reproduction. Check why it failed. Derive the expected result independently from a contract, a hand-checked example or a trusted reference.

Choose inputs by the distinctions the behavior must make. Sample equivalent inputs. Keep exact cutoffs, state transitions and combinations that expose different mistakes. A case table can share setup. Each row should contribute evidence. See [choosing cases](writing-good-tests.md#choosing-cases).

## 3. Implement and Verify (GREEN & Refactor)

Fix the cause across the affected path within scope. A small reproducer may expose a shared design error. Preserve working behavior and change only the parts needed for the full outcome. Run the focused check and related suite, then recheck affected behavior after refactoring.

When the risk lies between components, exercise them together early. Keep the condition that triggers the failure, including scale or timing when relevant. Use controlled doubles for external or costly dependencies when they preserve the distinction under test. Identify what still needs a real environment.

## 4. Choose What to Keep Before Commit

Review the combined changes, including new files and affected tests. Group cases by the failure they catch. Merge equivalent cases and replace assertions about a retired helper with checks of the behavior callers still need. Keep unique regression examples. When coverage is uncertain, replay the original failure before removing its last check. [Keep recurring checks](writing-good-tests.md#test-portfolio-maintenance) where maintainers can run them and leave one-off probes out of the suite.

For example, an offline package can contain every image yet pair a historical report with the latest plot. Export two runs of one experiment with different plots. Compare the packaged images with the originals selected by the user. Reuse the existing export fixture and retain a separate missing-image case if it protects error recovery.

## 5. Report Evidence

State what the check demonstrated, which important effects remain unverified and where to repeat the check. Keep reproducible commands with the relevant test or project notes when useful.
