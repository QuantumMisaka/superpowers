# Codex native subagent adapter

Codex is the primary development entry; OpenCode and dsh use their own native adapters (`opencode-tools.md`, `dsh-tools.md`). Always inspect the active session's tool schema and advertised roles first, since CLI versions, profiles, and transport surfaces differ.

## Dispatch and continuation

Check existing results and active assignments first. Answer status questions from current evidence when it suffices. For authorized delegation, [choose the role by deliverable](role-selection.md) and check the project's AGENTS.md and active profile.

- **Running worker**. On V2, use `send_message` to add information to the existing assignment. It queues a message without waking an idle agent.
- **Idle worker**. Use `followup_task` on V2 or `send_input` on V1 to continue a repair with the original context. For independent review, choose a reviewer outside the implementation.
- **New assignment**. Use `spawn_agent` with the advertised `agent_type` and `fork_turns: "none"` where supported. Include goal, sources, applicable constraints, owned files and acceptance checks in `message`. The role supplies model and effort. A full-history fork inherits the parent's model and effort.
- **Capacity**. Treat `max_concurrent_threads_per_session` as a ceiling. Reuse retained agents or work locally when full. V2 has no `close_agent`. On V1 with that tool, release reviewers after review and implementers after acceptance.
- **Shared checkout**. Independent contexts share the worktree and Git index. Separate concurrent writes and serialize index updates, generated outputs and integration.

## Waiting on children

Continue independent local work while results arrive. When idle, use `wait_agent` for mailbox activity, observing any agreed reporting deadline. On timeout, reconcile status and resume waiting if nothing changed. Send progress when there is a meaningful change, a decision needs attention, or a scheduled update is due.

## Role and model selection

If a named role is unavailable, give the generic agent the [role definition](role-selection.md) and bounded task. Use the configured generic defaults (`[agents].default_subagent_model` and `default_subagent_reasoning_effort` where available). For an explicitly authorized override on a generic isolated fork, supply both `model` and `reasoning_effort` from the active catalog. Check actual sandbox permissions separately from role instructions. [Optional native installation](subagent-install.md) provides GPT or DeepSeek registrations.

## Cross-session review packages

When an independent review runs in a separate top-level session without direct subagent tools, exchange context through a repository-local package directory (`.superpowers/review-packages/<handoff-id>/` with `request.md`, `result.md`, and `decision.md`), or use the repository's governance review helper when applicable. The main session verifies cited evidence and owns the final accept/follow-up decision.

## Environment Detection and Codex App Finishing

Before creating worktrees or integrating branches, check workspace state with read-only git commands:

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

- `GIT_DIR != GIT_COMMON`: check `git rev-parse --show-superproject-working-tree` to distinguish a submodule from a linked worktree (`using-git-worktrees`).
- Empty `BRANCH`: detached HEAD. When a managed Codex App sandbox blocks branch or push operations, commit the verified work locally and let the user finish via the App's **"Create branch"** or **"Hand off to local"** controls (`finishing-a-development-branch`).
