# Antigravity CLI (`agy`) Tool Mapping

Skills speak in actions ("dispatch a subagent", "create a todo", "read a file"). On the Antigravity CLI (`agy`) these resolve to the tools below.

| Action skills request | Antigravity CLI equivalent |
|----------------------|----------------------|
| Dispatch a subagent (`Subagent (general-purpose):` template) | `define_subagent` for a transient role, then `invoke_subagent`. Built-ins: `self` for full-capability work, `research` for read-only exploration. Use `workspace: branch` for isolated writes and `inherit` for read-only tasks. |
| Follow up, inspect, or stop | `send_message` to the agent; `manage_subagents` to list or kill. |
| Task tracking ("create a todo", "mark complete") | `update_steps` for the live plan and checklist. For a durable checklist, write it with `write_file` and edit it with `edit_file`. **Not** `manage_task`, which manages background processes. |
| Multi-worker coordination | `swarm_manage`, `swarm_post_message`, `swarm_read_board`, `swarm_wait`. |

## Task tracking

`manage_task` manages background processes (`list`/`kill`/`status`/`send_input`)
and is **not** a checklist. When a skill says to create a todo list or track
tasks, use `update_steps` for the live plan. If the checklist must survive the
session or be reviewed as an artifact, keep a markdown checklist with
`write_file` and update it with `edit_file`.

At the start of any multi-step task, record every step of the plan. As you
complete each step, mark it done. If the plan changes, update it. Keep it
current — it is your source of truth for what remains; once the conversation
gets long, re-read it before starting each step.
