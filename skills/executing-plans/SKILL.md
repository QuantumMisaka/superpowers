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

Work in dependency order. Verify each package at the affected interface. At a decision point, compare the result with the user's original difficulty. If local gains leave it unchanged, reassess the cause before repeating the work. Update the [remaining plan](../writing-plans/SKILL.md) and assignments to cover the affected path, retaining work that still holds. When a pilot succeeds, complete the agreed rollout within the authorized scope. Record decisions that future maintainers will need.

Check the current plan against the user's agreed outcome. Run all applicable plan-level checks on the combined result before final review, including any after the last task. For example, after migrating a parser and its callers, run a representative input through the public command. Report the outcome and carry material unresolved findings into the handoff or PR. Use `finishing-a-development-branch` when integration or cleanup is requested.
