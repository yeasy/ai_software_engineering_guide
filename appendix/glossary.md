## 术语表

本表仅收录 AI 时代软件工程的核心概念与本书重点讨论的工程术语（常规软件工程基础概念不另收），按首次集中讲解的位置排列。

| 术语 | 英文 | 释义 | 详见 |
| --- | --- | --- | --- |
| 编码智能体 | coding agent | 能自行阅读代码库、规划并修改程序、调用工具与运行验证的 AI 系统，文中简称智能体。 | [第一章导读](../01_intro/README.md) |
| 交付周期 | cycle time | 本书指从开始修改到变更可供真实用户使用的完整耗时，包括评审、排队与发布等待；DORA 的变更前置时间（change lead time）只从代码提交算到部署上线。 | [1.2 节](../01_intro/1.2_cycle_time.md) |
| 理解债 | comprehension debt | 代码库增长速度超过团队真正理解速度所积累的隐性欠账，常在排障和二次改动时爆发。 | [1.4 节](../01_intro/1.4_team.md) |
| 氛围编程 | vibe coding | 只凭自然语言提示和运行表象反复让 AI 修改、不细读代码实现也不承担长期维护责任的探索式写法。 | [2.1 节](../02_economics/2.1_two_quadrants.md) |
| AI 垃圾代码 | AI slop | 智能体为快速通过眼前测试而生成的臃肿、复制粘贴、局部特判堆叠、长期加速代码库腐化的低质代码。 | [2.3 节](../02_economics/2.3_entropy.md) |
| 单一事实来源 | single source of truth | 每条关键业务规则或权威数据只在系统一处维护，其余模块统一引用，避免多处副本漂移。 | [2.4 节](../02_economics/2.4_abstraction.md) |
| 架构决策记录 | architecture decision record (ADR) | 记录某项关键架构取舍的背景、决定、状态与后果的短文档，常附放弃的方案与复查条件。 | [3.2 节](../03_intent/3.2_design_adr.md) |
| 规格驱动开发 | spec-driven development (SDD) | 先以可检验的行为规格与验收用例界定预期，再由规格推导实施计划、代码实现与测试的开发方式。 | [3.3 节](../03_intent/3.3_spec_plan.md) |
| 业务不变式 | business invariant | 无论操作顺序或实现方式如何变化，业务上必须始终成立的硬性条件。 | [3.3 节](../03_intent/3.3_spec_plan.md) |
| 上下文腐化 | context rot | 随着上下文窗口填充大量无关或过期内容，模型表现明显下滑的现象。 | [4.1 节](../04_architecture/4.1_context_boundary.md) |
| 深模块 | deep module | 对外暴露极简接口、把复杂逻辑与内部状态严密封装在边界之内的模块结构。 | [4.1 节](../04_architecture/4.1_context_boundary.md) |
| AGENTS.md | AGENTS.md | 放在仓库中、面向编码智能体的项目入口说明文件，交代无法从代码直接看出的约定与验证命令。 | [4.3 节](../04_architecture/4.3_repo_knowledge.md) |
| 智能体技能 | agent skill | 按需加载的任务操作手册（常以 `SKILL.md` 为入口），可附带检查脚本与参考材料。 | [4.3 节](../04_architecture/4.3_repo_knowledge.md) |
| 海勒姆定律 | Hyrum's Law | 当接口的调用方足够多时，无论文档是否承诺，系统所有可观察的行为都会被某些下游依赖。 | [5.1 节](../05_legacy/5.1_brownfield.md) |
| 特征测试 | characterization test | 改造遗留代码前，用来如实记录并锁住系统现有外部行为（含历史怪癖）的保护性测试。 | [5.2 节](../05_legacy/5.2_archaeology.md) |
| 绞杀者模式 | strangler fig pattern | 在稳定接缝后用新实现逐块接管老系统功能，而非一次性推倒重写的渐进迁移策略。 | [5.3 节](../05_legacy/5.3_incremental.md) |
| Harness 工程 | harness engineering | 在模型之外，为编码智能体设计工具、自动检查、反馈回路、沙箱权限、检查点与轨迹记录的工程实践。 | [第六章导读](../06_harness/README.md) |
| 钩子 | hook | 在智能体调用工具前后或准备结束任务时由运行环境自动触发的程序：执行前可拒绝调用，执行后只能回传结果，结束前可阻止收工。 | [6.1 节](../06_harness/6.1_checks_over_prompts.md) |
| 架构适应度函数 | architectural fitness function | 嵌入 CI 的自动化检查，持续验证依赖方向、模块边界或安全规范未被破坏。 | [6.1 节](../06_harness/6.1_checks_over_prompts.md) |
| 模型上下文协议 | Model Context Protocol (MCP) | 将 AI 应用与外部数据源、业务工具以统一接口连接的开放协议。 | [6.2 节](../06_harness/6.2_tools_loops.md) |
| 反馈回路 | feedback loop | 智能体按“修改 → 运行确定性检查 → 根据报错修正”迭代直至达标或触发停止条件的闭环。 | [6.2 节](../06_harness/6.2_tools_loops.md) |
| 提示注入 | prompt injection | 攻击者将恶意指令藏入外部资料、网页、注释或工具返回中，诱骗智能体偏离原任务的攻击方式。 | [6.3 节](../06_harness/6.3_sandbox_injection.md) |
| 致命三要素 | lethal trifecta | 同一个智能体同时具备接触私密数据、读取不可信内容与对外发送信息三种能力的高危组合。 | [6.3 节](../06_harness/6.3_sandbox_injection.md) |
| 执行轨迹 | execution trace | 完整记录所用模型与配置版本、智能体读过的文件、工具调用、返回输出与代码变更的可审计日志。 | [6.4 节](../06_harness/6.4_checkpoints_traces.md) |
| 测试判据 | test oracle | 用来判定软件外部可观察行为是否符合约定的客观依据。 | [7.2 节](../07_verification/7.2_independent_acceptance.md) |
| 变异测试 | mutation testing | 在副本中故意注入微小逻辑错误（变异体），以此检验现有测试集能否真正识破缺陷的方法。 | [7.2 节](../07_verification/7.2_independent_acceptance.md) |
| 基于属性的测试 | property-based testing | 定义必须恒成立的业务不变式，由框架自动生成大量输入或状态操作序列寻找反例并缩减最小复现步骤的测试方法。 | [7.2 节](../07_verification/7.2_independent_acceptance.md) |
| 契约测试 | contract testing | 围绕跨服务或前后端共享的接口契约分别验证消费方与提供方，防止各自 mock 漂移的测试方式。 | [7.3 节](../07_verification/7.3_contracts_regression.md) |
| 视觉回归测试 | visual regression testing | 在固定视口、字体、数据与滚动状态下对比页面新图与基准图，捕捉意外布局与样式退化的测试。 | [7.4 节](../07_verification/7.4_ui_acceptance.md) |
| 合并队列 | merge queue | 在高频并行提交场景下让待合入的 PR 排队，把最新主干、排在前面的 PR 与当前 PR 合成候选提交，跑完集成检查后再放行的机制。 | [8.4 节](../08_multi_agent/8.4_merge_queue.md) |
| 留出集 | holdout set | 严格不参与提示词、技能或规则调优的独立评测题集合，用于检验改进是否真正泛化。 | [9.2 节](../09_evals/9.2_dataset.md) |
| 模型裁判 | LLM-as-a-Judge | 使用大模型按评分细则自动评判开放式任务产出的方法，必须定期以人工标注校准偏差。 | [9.3 节](../09_evals/9.3_grading_diagnosis.md) |
| pass@k 与 pass^k | pass@k / pass^k | 同题独立运行 $k$ 次，至少成功 1 次的概率（`pass@k`，衡量探索上限）与 $k$ 次全部成功的概率（`pass^k`，衡量生产可靠性）。 | [9.4 节](../09_evals/9.4_experiments.md) |
| 消融对照 | ablation study | 冻结其他条件、每次只移除或增补一项说明、技能或工具，测量该组件真实净收益的对照方法。 | [9.4 节](../09_evals/9.4_experiments.md) |
| 幂等性 | idempotency | 同一业务请求或恢复脚本因中断重试执行多次时，对外部系统产生的结果与执行一次完全相同的性质。 | [10.3 节](../10_operations/10.3_recovery.md) |
| 无人值守智能体 | unattended agent | 在夜间或后台独立运行、没有人实时盯着的编码智能体。它按预设的完成标准、沙箱边界和熔断上限工作，最后提交 PR 等人审批。 | [11.3 节](../11_autonomy/11.3_unattended.md) |
