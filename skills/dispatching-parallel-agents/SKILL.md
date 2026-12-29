---
name: dispatching-parallel-agents
description: Use when parallel work has clear benefit over coordination cost, with disjoint write sets and no shared state or sequential dependency.
---

# Dispatching Parallel Agents

## 1. Decide Whether to Parallelize

Dispatch in parallel when:
- Each work package can be understood and completed without waiting on results from the others.
- Write sets, output directories, and mutable resources are disjoint (a shared Git index, generated file, or running service makes tasks coupled even if source files differ).
- The parallel speedup clearly outweighs dispatch and integration overhead, and fits within the active harness's concurrency budget.

Handle work sequentially or in the main agent when failures share a root cause, system-wide context is required first, or the main agent can finish directly with less coordination. When each package also needs staged implementation, review, and repair checkpoints, use `subagent-driven-development`.

## 2. Prepare Focused Work Packages

Give each collaborator a question or deliverable, the starting evidence, the scope of permitted changes, what to return, and how to verify it. For example, three failures in one abort handler belong to one investigation; a separate read-only review of an unrelated parser can proceed alongside it.

## 3. Dispatch and Coordinate

Check who already owns each part. In Herdr, [check with existing collaborators](../herdr-collaboration/SKILL.md) before assigning related work. For independent tasks that still need an owner, choose a [subagent by deliverable](../using-superpowers/references/role-selection.md).

Start the work that will unblock the next decision or shorten delivery. Add parallel work while it brings independent evidence or saves time after coordination costs. Leave capacity free when more results would just wait for the same decision. If new evidence couples active tasks, share it with the affected owners, [revise the dependencies](../subagent-driven-development/SKILL.md#3-act-on-evidence-during-the-work) and continue the independent parts.

## 4. Verify and Integrate

For investigations, inspect the cited evidence and reconcile conflicting findings. For implementation, compare each diff with its assigned scope, preserve concurrent changes, and check the combined behavior before reporting the result.
