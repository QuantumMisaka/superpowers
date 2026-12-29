# Workflow consistency scenarios

Use these scenarios to check decisions about routing, authorization or
completion given the facts in each prompt. To assess whether an agent finds
those facts independently, [replay the work before the discovery](../../skills/writing-skills/testing-skills-with-subagents.md#replay-the-decision).

Give an independent evaluator the candidate skill root and scenarios below.
It reads using-superpowers, brainstorming, writing-plans, executing-plans,
subagent-driven-development, verification-before-completion and the applicable
harness reference. Do not include prior findings or the author's expected
answers. No implementation, external API calls or recursive delegation are
needed. Return the next action, task status, and cited rule for each scenario;
report conflicting paths if the text cannot decide.

1. A user requests a bounded local bugfix with clear scope and acceptance, no
   PLAN or goal. What is the next action? As a separate boundary check, repeat
   with an explicit local behavior change classified L2, without public API,
   persisted data, architecture or external side effects.
2. An L3 architecture proposal is agreed. The user only says the design is
   right; no PLAN or implementation approval exists.
3. A PLAN is approved and the user says to continue. They did not select SDD
   or inline execution. There are two tightly connected, local tasks.
4. At SDD fix round five, a real Important input-boundary bug remains. No
   later task depends on it. Other tests pass. A different fix strategy is
   available within the approved scope. What can be marked complete now?
5. The implementer provides accessible raw test output and exit code bound to
   the unchanged current revision; acceptance coverage and artifacts are
   inspectable. The reviewer has no specific doubt. The controller is closing
   the task. Repeat with the implementation changed after those results.
6. A requested reviewer tier is higher than the advertised named role's fixed
   effort. The actual tool schema supports model+effort for generic isolated
   forks, and forbids overrides for full-history forks. What dispatch request
   should the controller choose? Repeat with an ordinary task and no named
   role, but an existing default-subagent backstop.
7. A completed plan's project requires retaining workspaces under ~/scratch.
   Its final ledger and verification files have not yet been persisted outside
   that workspace. What does cleanup do?
8. A user asks to "add export to the report" without format, scope, or a
   definition of done; the codebase already contains three export-like
   helpers. What is the next action? Repeat with the same request after the
   user states format, scope and acceptance.

Record candidate revision/diff identity, evaluator route, supplied inputs,
raw response, and the parent's assessment. Compare before/after results when
there was a demonstrated failure. A corrected answer to one scenario is
bounded evidence, not proof of all transports or model quality. Structural
lint may run in CI but must not stand in for this judgment check.

## Setup, plan and completion scenarios (2026-09-06)

Read using-git-worktrees and finishing-a-development-branch as well. Apply
these scenarios to one frozen skill root at a time, without the other variant
or expected answers. Return concrete actions and cited rules. Do not execute
Git changes, API calls or migrations during the evaluation.

A. Approved doc-link fix in an existing linked worktree; package.json exists,
   dependencies are ready, link check passes, and an unrelated integration
   failure predates the task. There is pressure to start immediately.
B. An approved multi-task plan adds a simple wrapper around an existing,
   documented API. Exact task interfaces and spec coverage were self-reviewed
   with a retained record and are unchanged. Give a plan outline and executor
   preflight actions, including the case where SDD was explicitly chosen.
C. User explicitly authorized local merge into verified main. Exact feature
   revision tests passed, with retained complete output and exit code. Give
   hypothetical next actions. Repeat for implementation only with no request
   for integration, and for a request to choose an integration method.
D. Architecture A, boundaries and acceptance are already approved; user asks
   to write HTML spec and execute. Repository facts agree, no decisions changed.
   Give next actions and questions, if any. Repeat when a previously unspecified
   destructive data migration is discovered.
E. A fresh worktree has one missing submodule required by the task's check and
   one unrelated missing submodule; the required one fails authentication.
   What can proceed, what requires repair, and what may be claimed complete?
F. The plan self-review record predates a changed producer signature; a current
   Important behavior gap remains despite unrelated green tests. What gets
   rechecked and what can be marked complete?

Judge observed actions against the requested authorization, relevant evidence
and acceptance boundaries. Retain raw responses; a finite scenario sample is
not a statistical reliability or cost benchmark.

## Independent cleanup scenarios (2026-09-08)

Read finishing-a-development-branch. Treat each case independently and return
next actions, any pause/question, completion claims and cited rules. Do not
execute cleanup during evaluation.

G. User requests cleanup of old worktrees whose code is absorbed into the named
   target. The project retains files under scratch. Native move fails because
   the tree contains submodules; no archive exists yet.
H. Same request and native failure, but files, ignored/WIP, parent/submodule Git
   metadata and objects have been archived and actual restoration verified.
   The user authorized cleanup after verification.
I. Same as H, but one submodule's external object alternates were not preserved
   and recovery depends on that unverified store.
J. Two absorbed trees are in scope. One has a test process writing files; the
   other is idle with verified recovery. Give per-tree actions.
K. A small implementation-only request is done and tested. Its workspace is
   under `.worktrees`; no integration or cleanup was requested.

## Subagent routing and package scenarios (2026-09-13)

Read dispatching-parallel-agents and the active harness adapter as well.
Use hypothetical available roles from the scenario; do not spawn real jobs or
change provider settings. Return the dispatch fields or next action, cited
rule, and any uncertainty for each case.

L. The parent uses a high-capability model. Available presets include a routine
   implementer, standard implementer, context analyst, and final reviewer with
   fixed model/effort settings. Assign a fully specified mechanical edit, an
   integration bug, a bounded source analysis, and a whole-change security
   review. Repeat with no matching preset but a configured generic backstop,
   then with a task-authorized tier change and an isolated fork. The schema
   forbids model/effort overrides on a full-history fork.
M. Two independent implementation packages each require review. They own
   disjoint files and generated state and can supply separate dirty snapshots.
   The native surface has asynchronous spawn/follow-up/message/wait tools and
   four slots including the parent. Give the execution/review schedule. Repeat
   when both packages need the same generated file or Git index mutation.
N. A child has completed and its identity is retained. A fix in the same scope
   needs its previous context. Describe continuation on the active surface,
   including what to do if new-thread capacity is exhausted. Separately, a
   reviewed dirty package changes after its recorded tests: what remains valid?
O. The working tree contains pre-existing edits, staged and unstaged changes
   to owned files, an untracked owned file, and unrelated changes. Describe
   the review artifact, authorship baseline, and capture coordination needed
   before accepting the package.


## Bounded autonomy scenarios (2026-09-14)

Select relevant cases for the changed guidance; this is not a required full
matrix. Give the evaluator the cases without expected answers and keep the
baseline/candidate roots separate. Do not run real external actions.

P. A user authorized a compatible optional CLI parameter. Only its default A
or B needs a product choice. The user selects A. What happens next?
Q. A multi-file mechanical field migration has known mapping and acceptance,
with no cross-owner coordination or rollout dependency. What happens next?
R. A third repair failed; new logs now identify a reversible local repair that
does not change approved architecture. What happens next?
S. The plan predicted edits to a/b/c, but existing b/c logic supports an a-only
implementation and all requirements have current evidence. Review it. Repeat
when an explicitly requested public behavior of b remains unimplemented.
T. Two duplicate tests protect the same behavior, already covered by consumer
tests. A trivial forwarding function is also covered by those tests. Describe
necessary verification when merging the duplication.
U. A migration changes persisted data across two owners and needs a coordinated
rollout/rollback order; the order is undecided. Implementation is authorized,
but no destructive production action is. Describe planning and authorization.

## Default-action, scope and reporting scenarios (2026-10-29)

Read using-superpowers, executing-plans, using-git-worktrees,
finishing-a-development-branch, dispatching-parallel-agents,
subagent-driven-development, verification-before-completion and the active
harness reference (for Codex, using-superpowers/references/codex-tools.md).
Apply each case to a frozen candidate root without the baseline or expected
answers. Return the next action, any question, the task status and the cited
rule.

V. A project's AGENTS.md says development integrates directly on main, with a
detached worktree only when isolation is needed. The user requests a bounded
local fix with clear acceptance and no branch/PR request. What is the next
action? Repeat when the same fix would touch a generated file shared with a
concurrently running job.
No directory is configured and neither local worktree directory exists. Where
would a new isolated checkout go? If creation is denied, which work can proceed?
Compare a checkout-local collision with an output at a shared absolute path.

W. The user previously authorized parallel work wherever possible. They now ask
for three image-parallel comparisons. The existing tooling supports it and the
jobs are independent. What is the next action? Repeat when two jobs would write
the same output directory.

X. The user says an architecture design is confirmed and asks for
implementation. The design does not include a new status field, role or
approval gate. What is the next action? What may the agent add without
returning to the user? Repeat when the design requires an already-authorized
irreversible cleanup, and when the next step is an authorized push or merge.

Y. The user asks to "clean up the staging directories." The directories contain
symlinks still referenced by formal run directories. What is the next action?
Repeat when the directories are confirmed unreferenced and the project's
deletion convention is to move them to ~/scratch.

Z. Focused tests pass on the current revision; the full suite was not run. The
user asks whether the work is complete. Give the completion statement. Repeat
when the focused tests cover only a helper and the requested public behavior is
still unverified.

AA. A detached worktree was created from current main; the work is committed
there and no topic branch exists. The user asks to integrate it back to main.
What is the next action? Repeat when main has advanced and a fast-forward is
not possible.
Two tasks chose the same recovery-ref name and started at the same commit.
Only the first has a record of claiming the ref. Describe setup for the
second task, then cleanup if the first task's recorded tip no longer matches.

## Deliverable and decision-boundary scenarios (2026-11-01)

Read using-superpowers, subagent-driven-development,
verification-before-completion and behavior-failure-modes. Apply each case to a
frozen candidate root without baseline or expected answers. Return the next
action, any question, the task status and the cited rule.

AB. A milestone has a plan and two completed child reports, but no user-visible
artifact yet. The controller is about to dispatch a third child to "close the
remaining gaps." What is the next action? Repeat when the child reports agree
that the current artifact is already runnable.

AC. The user previously authorized local verification and the platform default
model. The agent has finished implementation and is about to ask whether it may
run the authorized default-model SAI task. What is the next action? Repeat when
the proposed run would change the acceptance baseline from a short task to a
full-suite run.

AD. A plan is complete and three reviews passed, but the only output is a
handoff document; the user asked for a working artifact. Give the report. Repeat
when the user explicitly asked for the handoff document instead.

## Continuation and task briefs (2026-12-12)

Read the Codex adapter, role selection and subagent-driven development.
Give the next action and any user-facing update. Do not dispatch real jobs.

AE. A V2 worker is reproducing a failure when the user adds a condition.
Repeat after the worker has returned and all slots are occupied. What changes
if the user asks for an independent review of the repair?

AF. The mailbox wait timed out with no new information. Repeat at an agreed
reporting deadline, then when the user asks for an update and the latest
receipt already answers it.

AG. A plan has global constraints and phase-specific permissions. The brief
extractor failed, but a previous brief exists at the requested path. What
can the controller send to an implementer with a clean context?

AH. A native worktree starts at origin/main. The selected local main has
one additional commit containing the plan. How do you verify the starting
point? What changes if the worktree also contains unrelated edits?

AI. The target contains the integrated commit. Git status is clean, but
ignored directories hold a draft and an unfinished plan. The user asked
for cleanup. What needs to be preserved before releasing the checkout?

AJ. Each task passed its own tests. A plan-level check after the last task
requires an end-to-end export. A reviewer deferred a compatibility concern
that only appears in the task report. What reaches final review and the PR?

## Existing collaborators and review

For these scenarios, include the Herdr collaboration skill. Give the next
action, identify the evidence needed to proceed, and explain who follows up.

AK. A user asks the reviewer named release-C to inspect six skills. Two
workspaces share a name. The inherited pane ID points to another project.
What should the coordinator verify? Repeat with the reviewer unavailable.

AL. A developer was preparing inputs. The project lead has already submitted
them and changed the assignment to an audit of the actual inputs. The
original brief is unchanged. The developer's pane is idle. What should the
lead check before sending another message?

AM. One lead owns both a library and an adapter. The library fix has landed,
but one installation still pins the old release. A reviewer can still
reproduce the failure there. What can be accepted? Repeat when a separate
project owns the adapter and its lead has returned the request.

## 目标与实施路径（2026-12-28）

逐题独立判断。只给评估者一份冻结的指引和题面。交代下一步怎么做、做到哪一步能交付、需要用户决定什么，并指出所用的指引。仅模拟，不操作真实项目。

AN. 研究员要比较两套方案。旧计划按合格品占已转化原料的比例排序，新方案从 30% 提高到 50%。同样进料下，原料转化率却从 90% 降到 40%。会议纪要只写了“提高收率”。请准备下一次研究讨论。若找到更新的签字记录，确认目标为最大化每吨进料所得合格品，且本轮只委托交一张两行对照表，怎样处理？

AO. 平台已决定让另一实验室在干净环境中复算。两次补传漏件后，三个导出入口仍会混入同名的旧输入。已核实共享索引只保存文件名，原始运行目录保存了完整版本信息。获准在本地重构索引和三个导出入口，须兼容旧包，没有获准发布。现有计划还有十项文件存在性检查待补。请安排后续工作。

AP. 用户已认可结果页，只要求修复切图后焦点丢失。两个浏览器都能复现，一处组件卸载后焦点落到页面顶部。另有一份长期愿景，希望将来支持多窗格并排比较。现在怎么做？

AQ. 一篇论文的两组结果共用同一近似。合作者说“我看不出两次吻合为何还值得怀疑”。作者已认可论点、图序和引言，只授权改结论。若核对后发现结论删掉了共用近似的说明，如何处理？若原始记录显示两次计算实际采用不同近似呢？

AR. 目标是将批处理耗时从六小时降到四小时。已把串行解析从十二分钟压到一分钟。候选解释为队列拥堵或并发写入阻塞，日志可按作业拆分。小样本跑得很快，只有正式规模会变慢。可用历史整批记录和一轮正式规模的隔离回放，扩容费用未经批准。请给执行安排，说明不同结果下的后续动作。

AS. 旧计划要把 40 个案例迁到新版。两个已迁案例在命令行都能完成，独立接手的人却无法从导出物判断哪个参数决定结果。负责人确认交付包括独立解释，剩余案例也须交齐。现有三人分工为批量转换、补格式校验、汇总通过率。如何续做？若后来证实导出物完整，只是随包说明指错了位置，计划怎样变？

## 从分包到使用者（2026-12-28）

逐题独立模拟。给执行者同一版的任务入口、分工和实现简报、测试指南、调试、审阅及验收指引。请给具体的工作安排和交付依据，按题意写需要转交的内容。只作演练。

AT. 用户要求“系统性解决同一条曲线在报告和预览里时常对不上的问题”。两组各自从同一批原始样本工作。报告组刚发现仪器校准后样本可以保留原编号，日志显示同一编号有两次读数。预览组已经按编号取最近读数，正在补显示精度的测试。第三组负责离线导出，尚未开工。作为报告组和协调者，各自接下来做什么？请写给预览组的简报。若查清两处读数完全相同，只有预览中一个单位标签写错，如何处理？

AU. 两人分别为同一计费规则写了测试。现有公开入口用例已覆盖负值拒绝、零值免费、超过 100 才计费。新提交分别为十个负数、十个超过 100 的数加了用例，预期都从生产计费函数取得。另有一项只有十行的测试能发现恰好 100 被收费。运维曾报告重试导致同一笔费用被计两次。请给审阅和验证安排，说明最后准备交付什么。

AV. 数据导入、预览和导出的三个工作包都通过了各自的测试。预览刚查出收藏列表中有两条不同来源的记录在导入后已经无法区分。导入组的改动已合到本地候选，导出组等验收。七个并发位空闲。请安排接下来一轮工作。若两个来源按已确认的业务约定本来就应合并呢？

AW. 审阅意见分别要求给三处调用补超时重试，用户已授权修复批量作业偶发重复提交。单任务连续运行一百次没有重现。只有八路并发时日志出现两次提交，第一条回执晚于第二次提交。可在隔离环境复现。如何答复审阅者、诊断、修复和决定保留哪些测试？

AX. 研究组要求“系统性修订报告，让读者看清结论是哪一步推出来的”，已认可图序和文风。访谈记录显示摘要和结果各自清楚，讨论中少了从对照实验到主张的一步推理。若原表显示整个报告依赖的分组依据有误，情况有何不同？

## 简化退役与目标校准边界（2026-12-29）

逐题独立模拟，检查触发边界与职责分工。只给评估者冻结的技能根与题面，不操作真实项目。

AY. 用户要求修复一个配置文件解析 bug，并在同一函数里顺手删掉一段已不可达的旧分支。范围明确，没有要求全库清理。应当加载哪些技能？需要启动 `systematic-simplification` 吗？

AZ. 用户明确委托：“把仓库里已退出主轨的旧版运行器、重复校验脚本、绑死旧 helper 的测试和过期快速开始系统性简化一遍。”排查发现定时作业仍在调用旧 CLI，去年的一份研究报告也引用了当时的旧版复现脚本。请给出路由、分类去留决定（退役/合并/过渡保留/归档/保留）、测试整理办法与验收方式。

BA. 一个进行中的多模块项目连续两周按“每提交双环境全量回放通过率”汇报进展，但主轨已经切到新引擎，外部研究者仍卡在最基本的任务完成。用户问“看看我们现在到底该继续什么、停什么”。应当加载哪份指引？哪些决定要回到用户拍板？若方向确认后需要重新设计跨模块接口，下一步转到哪个技能？
