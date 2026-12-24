# 按所需成果选择角色

先查已有结果和在途任务。获准委派后，当并行能缩短等待或独立判断可能改变决定时再分工。明确的小任务直接做。

## 分工与验收

说清目标、材料版本、约束、可写范围和验收依据。按接手者要回答的问题给材料。

- **续做或返修**优先找原执行者，交代上次决定、依据和未完事项。
- **独立取证**给问题、原件和判据，让取证者先形成判断，再对读已有解释。
- **审查主张**给原句或实际变更，请审阅者指出支持它的证据和足以改变结论的反例。

| 要解决的问题 | 角色 | 关键材料 |
| --- | --- | --- |
| 下一步值得投入什么 | [capability-advisor](roles/capability-advisor.md) | 项目现状、已有任务、可用能力 |
| 事实、根因或设计沿革 | [context-analyst](roles/context-analyst.md) | 调查范围与可定位的一手来源 |
| 哪个方案更合适 | [design-analyst](roles/design-analyst.md) | 候选方案、约束与取舍 |
| 局部实现或复现 | [routine-worker](roles/routine-worker.md) | 目标行为与检查方法 |
| 跨文件实现或集成修复 | [standard-worker](roles/standard-worker.md) | 接口、调用方、回归命令和必要的重试上限 |
| 撰写或审阅交付文稿 | [document-writer](roles/document-writer.md) / [document-reviewer](roles/document-reviewer.md) | 读者、用途和读者可访问的来源 |
| 科学证据支持什么解释 | [paper-analyst](roles/paper-analyst.md) | 研究问题、原文与图表 |
| 怎样写清科学判断 | [paper-writer](roles/paper-writer.md) | 作者立意、读者、体裁和证据 |
| 目标还差什么，下一步做什么 | [progress-reviewer](roles/progress-reviewer.md) | 目标与现有产物 |
| 单个工作包能否交接 | [task-reviewer](roles/task-reviewer.md) | 实际变更与验证结果 |
| 整体交付能否采用 | [final-reviewer](roles/final-reviewer.md) | 核心使用路径与验收证据 |
| 长任务何时需要处理 | [monitor](roles/monitor.md) | 运行标识、日志与回报条件 |

按待决问题选择审阅者。已有证据足够作决定就收口。独立审查交给未参与实现的人。可并行调查，共用索引、生成文件或服务的写入要错开。多包返修见[分包实施](../../subagent-driven-development/SKILL.md)，独审见[审查说明](../../requesting-code-review/SKILL.md)。

优先用已注册的[原生角色](subagent-install.md)。只有通用子代理时传入角色正文和任务，沿用当前模型。无法委派时由主代理说明并自行处理。权限与并发上限以平台为准。调用细节见 [Codex](codex-tools.md)、[OpenCode](opencode-tools.md)、[dsh](dsh-tools.md)、[Kimi Code](kimi-code-tools.md) 或 [Antigravity](antigravity-tools.md)。
