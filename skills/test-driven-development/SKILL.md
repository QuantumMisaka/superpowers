---
name: test-driven-development
description: Use when testing a feature or bug fix, checking a behavior-preserving refactor, or deciding which development checks to keep before committing.
---

# Test-Driven Development

Protect the behavior the user needs at its nearest stable interface. First show that the check detects the failure. Decide what deserves ongoing maintenance once you understand the fix.

## 1. Choose the Verification Path

| Change | How to verify it |
| --- | --- |
| Feature or bug fix | Add or extend a focused case for a stable requirement. While exploring a failure, start with a temporary reproducer. |
| Behavior-preserving refactor | Compare baseline and candidate runs of the same relevant tests. |
| Documentation or formatting | Check rendering, links or formatting directly. |
| Configuration | Exercise the affected runtime behavior. Use parser or schema checks for metadata. |
| Agent instructions and skills | Use structural checks, link validation or realistic scenarios from `writing-skills`. |

When external services or heavy dependencies are involved, use a controlled test double or focused integration check and note any environment conditions alongside the result.

## 2. Establish Sensitivity (RED)

For a feature or bug fix, exercise the requested behavior before implementing the change. Confirm the check fails for the expected reason. If the change is already drafted, run the check against the prior revision or reproduce the regression in an isolated copy.

## 3. Implement and Verify (GREEN & Refactor)

Implement the smallest coherent change that satisfies the requirement. Run the focused check and related suite, then rerun affected checks after refactoring.

## 4. Choose What to Keep Before Commit

Review the changes and new files you intend to commit. Follow the project's testing requirements and keep the simplest check that catches each important failure. Combine duplicates, leave one-off diagnostics out of the commit, and [place recurring checks](writing-good-tests.md#test-portfolio-maintenance) where maintainers can run them.

For example, a network trace may reveal that a client stops after two transient failures. Reproduce the premature stop with a controlled transport. After the fix, keep a case in the retry suite that verifies success on the third attempt. The trace served its purpose during diagnosis.

## 5. Report Evidence

State what the check demonstrated and where its coverage ends. Keep reproducible commands with the relevant test or project notes when useful.
