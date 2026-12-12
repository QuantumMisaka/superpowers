# 按所需成果选择角色

先核对已有回执和在途任务。同一工作包补充条件或返修时，优先续派原执行者。需要独立判断时，交给未参与实现的审阅者。并发上限只约束同时运行的数量。

角色职责见下表，按需读取。优先用已注册原生角色；只有通用子代理时，把角色正文与任务说明一并传入（模型沿用当前配置）；无子代理工具时，主代理借用角色方法并说明执行方式。Codex 原生 GPT/DeepSeek 角色见[安装说明](subagent-install.md)按需选装；读写约束由工具权限与沙箱落实。

| 所需成果 | 角色 | 派发时须交代清楚 |
| --- | --- | --- |
| 发现可推动项目的能力与工作机会 | [`capability-advisor`](roles/capability-advisor.md) | 项目目标、当前状态、已有任务与本次可用能力 |
| 查清事实、根因或设计历史 | [`context-analyst`](roles/context-analyst.md) | 待回答的问题、一手来源与证据范围 |
| 比较候选方案并给出推荐 | [`design-analyst`](roles/design-analyst.md) | 期望结果、现实约束、既有决定与核心取舍 |
| 完成局部实现或行为复现 | [`routine-worker`](roles/routine-worker.md) | 目标行为、可写文件与核验方式 |
| 完成跨文件实现或集成修复 | [`standard-worker`](roles/standard-worker.md) | 接口契约、关联调用方、写集与完成标准 |
| 核验工作包或整体交付 | [`task-reviewer`](roles/task-reviewer.md) / [`final-reviewer`](roles/final-reviewer.md) | 实际变更、验收目标、已有证据与重点疑点 |
| 形成文稿或审阅表达 | [`document-writer`](roles/document-writer.md) / [`document-reviewer`](roles/document-reviewer.md) | 主读者、文档用途、核心来源与已定取舍 |
| 分析科学证据或撰写论文 | [`paper-analyst`](roles/paper-analyst.md) / [`paper-writer`](roles/paper-writer.md) | 研究问题、核心主张、证据与目标体裁 |
| 判断是否达成目标、下一步做什么 | [`progress-reviewer`](roles/progress-reviewer.md) | 当前目标、现有产物与完成标准 |
| 跟踪长任务与关键日志 | [`monitor`](roles/monitor.md) | 运行标识、观察入口与需回报的事件 |

## 能力发现与机会识别

用户问“还能让 Agent 帮什么忙”，或项目新阶段要定投入优先级时，可委派 `capability-advisor`。它基于现状推荐少量切入点，写清角色、产物与最小启动范围，核对既有任务与能力可用性；主代理收束范围并执行。明确的局部任务直接推进。

## 分工与验收

说明目标、全局约束、可写范围、判断依据和交付要求。独立调查可以并行，共用索引、生成文件或服务的操作要错开。涉及多包交接和返修时查 [分包实施](../../subagent-driven-development/SKILL.md)，需要独立审查时查 [审查说明](../../requesting-code-review/SKILL.md)。

例如，缓存优化先核实耗时分布。若瓶颈已经明确，直接处理并复测。若仍需比较缓存、批处理和队列调整的代价，再请设计分析者参与。

角色名与实际权限以当前 harness 注册状态为准；需查阅平台调用细节时，按需打开对应适配器：[Codex](codex-tools.md)、[OpenCode](opencode-tools.md)、[dsh](dsh-tools.md)、[Kimi Code](kimi-code-tools.md) 或 [Antigravity](antigravity-tools.md)。
