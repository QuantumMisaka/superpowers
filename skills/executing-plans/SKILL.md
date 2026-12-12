---
name: executing-plans
description: Use when executing an existing implementation plan directly; ordinary unplanned L1/L2 work does not need this skill.
---

# Executing Plans

Load an approved plan, verify its assumptions against the codebase, execute the work packages, and deliver verified results.

Choose direct execution when coordination is simple; delegate independent packages via `subagent-driven-development` or `dispatching-parallel-agents` when isolated context or parallelism pays off.

## Check the plan

Compare the goal, assumptions, interfaces and dependencies with the current checkout. Reuse the existing progress record. Resolve implementation details locally and bring material changes in scope, design or authorization to the user.

## Execute and verify

Work in dependency order. For each package, verify the acceptance criteria at the affected interface. If evidence invalidates a later step, update the remaining plan and retain completed work. Record decisions that future maintainers will need.

Return to the original plan for overall acceptance checks, including any after the last task. Run them on the combined result before final review. For example, after migrating a parser and its callers, run a representative input through the public command. Report the outcome and carry material unresolved findings into the handoff or PR. Use `finishing-a-development-branch` when integration or cleanup is requested.
