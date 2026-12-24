---
name: finishing-a-development-branch
description: Use when development is ready for integration or the user requests cleanup of completed worktrees.
---

# Finishing a Development Branch

Complete the requested delivery, integration, retention, or worktree cleanup using checks matched to the actual operation.

## 1. Select the Path and Verify Relevant Evidence

When tests change, [review them before committing](../test-driven-development/SKILL.md#4-choose-what-to-keep-before-commit). Before direct delivery, merge or PR, [check the combined change](../verification-before-completion/SKILL.md#review-test-coverage-across-the-change) against the starting revision or target branch. One review covers both when the changes are identical.

| Requested Action | Verification Before Acting | Operation |
| --- | --- | --- |
| **Direct delivery on target branch** (or retain current workspace) | Verify or reuse current-workstate checks covering the task (`verification-before-completion`) | Report completed outcome, evidence, and workspace path; no branch/PR menu needed |
| **Local merge / fast-forward into target branch** | Task checks pass; target branch and `refs/superpowers/work/<name>` (if detached) verified | Switch to main checkout, merge/fast-forward target, rerun relevant checks on merged result, then clean up owned worktree if requested |
| **Push and create PR** | Task checks pass; remote and target branch verified | Push branch (or `HEAD:refs/heads/<branch>`), create PR, and retain worktree for review iteration |
| **Independent worktree cleanup** | Verify commits are absorbed into the target branch, worktree is not in active use, and any unmerged/dirty state is archived | Archive to `~/scratch` (or project retention path) and remove stale worktree registration; unrelated software test failures do not block cleanup |
| **Explicit discard** | User explicitly requested discard and confirmed the concrete commit/file loss list | Preserve any required recovery archive per project rules, remove worktree/branch as confirmed |

If the user asked for help choosing an integration method without specifying one, offer only the options that fit the project's collaboration mode (e.g., integrate into `main` vs. retain workspace for `main`-first repos; local merge vs. PR vs. retain for branch/PR repos).

## 2. Inspect Workspace and Target

Record the current worktree root (`git rev-parse --show-toplevel`) and identify the target checkout with `git worktree list --porcelain` before switching directories. For detached work, verify the task's recorded worktree, recovery ref and tip match this checkout and `HEAD`; a name or matching commit alone is not ownership.

## 3. Integrate Changes (When Requested)

### Local Merge or Fast-Forward

```bash
cd "$target_checkout"
git checkout <target-branch>
git merge <feature-branch-or-work-ref>
```

Run the relevant verification on the integrated result. If a check fails after merging, keep the worktree and recovery ref intact while diagnosing and fixing the issue.

### Push and Pull Request

Push the branch to the remote and create the PR with `gh pr create` (after `gh auth status`) or the repository's forge CLI. Include deferred findings that affect use or follow-up in the PR description, together with their impact. Keep the worktree in place until the PR is merged.

## 4. Clean Up or Archive Worktree

When cleaning up after a verified local merge or an independent cleanup request:

1. **Verify ownership and absorption**: Confirm the worktree is not used by another active session and its commits are reachable from the target branch (or archived).
2. **Inspect local work** in the target worktree. Run `git status --porcelain --untracked-files=all --ignore-submodules=none` and `git ls-files --others --ignored --exclude-standard --directory`. Inspect ignored directories for drafts, saved sessions and unfinished plans, especially `.superpowers/`. Check affected submodules separately. A clean status can hide all of these.
3. **Preserve recoverable state.** Follow project retention rules. Move or archive residual work to `~/scratch/` or the agreed location, verify the copy and record how to restore it. If submodules block `git worktree move`, preserve the checkout and its metadata. Before any unapproved loss, list the affected files and leave the worktree intact pending a decision.
4. **Release registration and owned refs**: After verifying the target or recoverable archive, release only this worktree's registration. From a remaining checkout, delete its recorded recovery ref with `git update-ref -d "$ref" "$tip"` using the expected owned tip. On mismatch, keep the ref and investigate. Keep named branches unless deletion was requested.
