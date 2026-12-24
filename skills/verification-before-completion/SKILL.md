---
name: verification-before-completion
description: Use when accepting delegated work, preparing integration, or judging whether partial checks support a broader delivery claim.
---

# Verification Before Completion

First check which question the result answers and which version of the materials it used. The recipient decides whether the work meets the goal. A monitor can confirm that a job ended.

## Match the claim to evidence

| Claim | What to check |
| --- | --- |
| An investigation supports a conclusion | Trace the decisive finding to the primary source and check its scope. |
| A revision preserves meaning | Compare the original and revised claims against the evidence, including conditions and citations. |
| An implementation meets requirements | Inspect the actual changes and exercise the affected behavior against the requirements. |
| A bug is fixed | Reproduce the original symptom, then verify the fix and regression check. |
| Tests pass or a build succeeds | Check the command, scope, exit status and output. Inspect the resulting build artifact. |

Use the narrowest check that supports the claim. Include staged, unstaged and untracked changes. Reuse results while inputs, implementation and environment still match. Recheck affected or uncertain parts.

## Review test coverage across the change

When tests change, the author or coordinator reviews the combined diff against the delivery baseline. Look for duplicate fixtures across contributions and tests for requirements that were dropped. After consolidation, rerun affected checks. Where coverage is uncertain, replay the original failure against the retained test. Distinguish checks run by CI from manual verification and flag any important gap.

## Report the outcome

Lead with what the user can use, the decisive evidence and where to find it. State limits alongside the result they qualify. If a check fails, identify the failure, its impact and the next action.
