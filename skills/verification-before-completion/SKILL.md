---
name: verification-before-completion
description: Use when accepting delegated work, preparing integration, or judging whether partial checks support a broader delivery claim.
---

# Verification Before Completion

First check which question the result answers and which version of the materials it used. The recipient decides whether the work meets the goal. A monitor can confirm that a job ended. When a fix crosses a package, environment, or project boundary, check the version the recipient actually loads or uses. For example, a library fix may pass locally while the application still loads the older release.

## Match the claim to evidence

| Claim | What to check |
| --- | --- |
| An investigation supports a conclusion | Trace the decisive finding to the primary source and check its scope. |
| A revision preserves meaning | Compare the original and revised claims against the evidence, including conditions and citations. |
| An implementation meets requirements | Inspect the actual changes and exercise the path the recipient uses. Follow revised examples and check affected links, including those pointing to retired instructions. |
| A bug is fixed | Reproduce the original symptom, then verify the fix and regression check. |
| Tests pass or a build succeeds | Check the command, scope, exit status and output. Inspect the resulting build artifact. |

Use the narrowest check that supports the claim. Include staged, unstaged and untracked changes. Reuse results while inputs, implementation and environment still match. Recheck affected or uncertain parts.

## Review test coverage across the change

When tests change, the author or coordinator reviews the combined diff against the delivery baseline. Ask what could still go wrong for the recipient if every local check passed. Exercise that risk at the handoff or in the combined result, reusing current evidence. Check that expected results are independent of the logic being checked.

Review [which checks to keep](../test-driven-development/writing-good-tests.md#test-portfolio-maintenance) across contributions. Consolidate duplicate setup, preserve distinct guarantees and retire checks tied to abandoned requirements. Rerun affected checks and replay the original failure where coverage is uncertain. Distinguish automated results from manual verification and flag important gaps.

## Report the outcome

Before handing off, check requests you sent and received. Distinguish items fixed by the implementer from returned items re-verified and closed by the original reviewer or authorized owner. For each open, returned, or unconfirmed item, record who will follow up and what event should trigger that check. When a correction supersedes an earlier result, name the downstream consumers (`I`) still referencing the old version.

Lead with what the user can use, the decisive evidence and where to find it. State limits alongside the result they qualify. If a check fails, identify the failure, its impact and the next action.
