---
name: receiving-code-review
description: Use when evaluating code review feedback before changing a worktree, especially when a finding may be unclear, risky, or inconsistent with the current contract.
---

# Receiving Code Review

Verify review feedback against the current implementation, requirements, and callers before modifying the worktree.

## 1. Understand the Feedback Together

Read the full review against the agreed outcome and cumulative diff. When a concern recurs across rounds, inspect what changed for the caller or maintainer across the whole revision. Group symptoms that may share a cause and check that explanation against real inputs. Keep unrelated findings separate.

For each finding, identify the affected behavior, check existing tests and decide whether to fix it, explain a different choice, or clarify a material ambiguity. A shared fix can resolve several comments. Verify the distinct effects and the combined result.

For example, three requests to add retries may trace to a single lost acknowledgement. Check whether the operation already succeeded before changing retry behavior. A second submission could make the reported problem worse.

If a product or architectural decision remains open, pause the work that depends on it and continue with independent findings.

## 2. Check Real Callers and Trade-offs

- Confirm whether a suggested abstraction or feature has actual callers in the codebase and justifies its maintenance cost.
- Check platform and version compatibility where relevant.
- Prioritize Critical and Important correctness, security, or regression issues; note Minor suggestions for later when they are outside the current scope.

## 3. Explain Decisions with Code and Evidence

Summarize how each finding was handled using the resulting code and verification output:
- Fixed items: state the change location and passing check. Request another review only if the repair creates a new risk that needs independent judgment.
- Declined or deferred items: state the technical reason (for example, "Legacy callers still pass `null` on this path, so the guard remains; covered by `test_legacy_input`").
