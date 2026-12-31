## 术语表

本表仅收录 AI 时代软件工程的核心概念与本书重点讨论的工程术语（常规软件工程基础概念不另收），按首次集中讲解的位置排列。

| 术语 | 英文 | 释义 | 详见 |
| --- | --- | --- | --- |
| 编码智能体 | coding agent | 能自行阅读代码库、规划并修改程序、调用工具与运行验证的 AI 系统，文中简称智能体。 | [第一章导读](../01_intro/README.md) |
| 交付周期 | cycle time | 本书指从开始修改到变更可供真实用户使用的完整耗时，包括评审、排队与发布等待；DORA 的变更前置时间（change lead time）只从代码提交算到部署上线。 | [1.2 节](../01_intro/1.2_cycle_time.md) |
| 理解债 | comprehension debt | 代码越写越多，团队对代码的理解却跟不上。修改功能或排查故障时，团队要花时间补上这部分知识。 | [1.4 节](../01_intro/1.4_team.md) |
| 氛围编程 | vibe coding | 用自然语言提出要求，根据运行结果反复让 AI 修改，很少阅读代码或考虑长期维护的探索式开发方式。 | [2.1 节](../02_economics/2.1_two_quadrants.md) |
| AI 垃圾代码 | AI slop | 能通过眼前的测试，却难以维护的生成代码。常见问题有大段重复、逻辑过于复杂、特例过多。 | [2.3 节](../02_economics/2.3_entropy.md) |
| 单一事实来源 | single source of truth | 每条业务规则或权威数据只在一处维护。其他模块从这里取得同一份定义。 | [2.4 节](../02_economics/2.4_abstraction.md) |
| 架构决策记录 | architecture decision record (ADR) | 记录某项关键架构取舍的背景、决定、状态与后果的短文档，常附放弃的方案与复查条件。 | [3.2 节](../03_intent/3.2_design_adr.md) |
| 规格驱动开发 | spec-driven development (SDD) | 先以可检验的行为规格与验收用例界定预期，再由规格推导实施计划、代码实现与测试的开发方式。 | [3.3 节](../03_intent/3.3_spec_plan.md) |
| 业务不变式 | business invariant | 无论操作顺序或实现方式如何变化，业务上必须始终成立的硬性条件。 | [3.3 节](../03_intent/3.3_spec_plan.md) |
| 上下文腐化 | context rot | 随着上下文变长，模型利用其中相关信息的能力可能下降。 | [4.1 节](../04_architecture/4.1_context_boundary.md) |
| 深模块 | deep module | 用简单的接口封装复杂实现和内部状态的模块。 | [4.1 节](../04_architecture/4.1_context_boundary.md) |
| AGENTS.md | AGENTS.md | 放在仓库中、面向编码智能体的项目入口说明文件，交代无法从代码直接看出的约定与验证命令。 | [4.3 节](../04_architecture/4.3_repo_knowledge.md) |
| 智能体技能 | agent skill | 按需加载的任务操作手册（常以 `SKILL.md` 为入口），可附带检查脚本与参考材料。 | [4.3 节](../04_architecture/4.3_repo_knowledge.md) |
| 海勒姆定律 | Hyrum's Law | 当接口的调用方足够多时，无论文档是否承诺，系统所有可观察的行为都会被某些下游依赖。 | [5.1 节](../05_legacy/5.1_brownfield.md) |
| 特征测试 | characterization test | 记录系统当前可观察行为的测试。它能发现行为变化，原有行为是否合理还要另行判断。 | [5.2 节](../05_legacy/5.2_archaeology.md) |
| 绞杀者模式 | strangler fig pattern | 保留稳定的调用入口，让新实现逐项接管旧系统的功能，直到旧实现可以下线。 | [5.3 节](../05_legacy/5.3_incremental.md) |
| Harness 工程 | harness engineering | 在模型之外，为编码智能体设计工具、自动检查、反馈回路、沙箱权限、检查点与轨迹记录的工程实践。 | [第六章导读](../06_harness/README.md) |
| 钩子 | hook | 运行环境在特定时机自动调用的程序。要阻止一次工具调用，检查必须在调用前完成。调用后再检查，可以发现问题，但操作已经发生。 | [6.1 节](../06_harness/6.1_checks_over_prompts.md) |
| 架构适应度函数 | architectural fitness function | 衡量系统是否满足某项架构目标的检查或指标。例如，检查模块间的依赖方向是否符合约定。 | [6.1 节](../06_harness/6.1_checks_over_prompts.md) |
| 模型上下文协议 | Model Context Protocol (MCP) | 将 AI 应用与外部数据源、业务工具以统一接口连接的开放协议。 | [6.2 节](../06_harness/6.2_tools_loops.md) |
| 反馈回路 | feedback loop | 智能体修改代码后运行检查，根据结果决定是继续修改，还是结束任务。达到预设的停止条件也要停下。 | [6.2 节](../06_harness/6.2_tools_loops.md) |
| 提示注入 | prompt injection | 攻击者将恶意指令藏入外部资料、网页、注释或工具返回中，诱骗智能体偏离原任务的攻击方式。 | [6.3 节](../06_harness/6.3_sandbox_injection.md) |
| 致命三要素 | lethal trifecta | 同一个智能体同时具备接触私密数据、读取不可信内容与对外发送信息三种能力的高危组合。 | [6.3 节](../06_harness/6.3_sandbox_injection.md) |
| 执行轨迹 | execution trace | 按顺序记录一次任务所用的模型与配置、文件访问、工具调用、返回结果、代码变更和停止原因。记录前要去除敏感信息。 | [6.4 节](../06_harness/6.4_checkpoints_traces.md) |
| 测试判据 | test oracle | 判断程序的实际行为是否符合预期的独立依据。 | [7.2 节](../07_verification/7.2_independent_acceptance.md) |
| 变异测试 | mutation testing | 在代码副本中引入细小改动，检查原有测试能否发现由此造成的错误。 | [7.2 节](../07_verification/7.2_independent_acceptance.md) |
| 基于属性的测试 | property-based testing | 先写出应当成立的性质，再由测试框架生成输入或操作序列寻找反例。发现反例后，框架可以将其简化，方便复现。 | [7.2 节](../07_verification/7.2_independent_acceptance.md) |
| 契约测试 | contract testing | 按同一份接口约定分别验证调用方和提供方，检查双方对请求和响应的理解是否一致。 | [7.3 节](../07_verification/7.3_contracts_regression.md) |
| 视觉回归测试 | visual regression testing | 在固定视口、字体、数据与滚动状态下对比页面新图与基准图，捕捉意外布局与样式退化的测试。 | [7.4 节](../07_verification/7.4_ui_acceptance.md) |
| 合并队列 | merge queue | 把最新主干、排在前面的改动和当前 PR 合成候选提交。必需检查通过后才允许合并。 | [8.4 节](../08_multi_agent/8.4_merge_queue.md) |
| 留出集 | holdout set | 不参与调优、专门用来检查改进对其他任务是否也有效的一组题。 | [9.2 节](../09_evals/9.2_dataset.md) |
| 模型裁判 | LLM-as-a-Judge | 使用大模型按评分细则自动评判开放式任务产出的方法，必须定期以人工标注校准偏差。 | [9.3 节](../09_evals/9.3_grading_diagnosis.md) |
| pass@k 与 pass^k | pass@k / pass^k | 每题尝试 *k* 次。至少成功一次的题目占比为 `pass@k`，每次都成功的题目占比为 `pass^k`。对单道题，这两个指标对应至少成功一次和全部成功的概率。 | [9.4 节](../09_evals/9.4_experiments.md) |
| 消融实验 | ablation study | 保持其他条件不变，分别启用和停用一项指令、技能或工具，比较它对结果的影响。 | [9.4 节](../09_evals/9.4_experiments.md) |
| 幂等性 | idempotency | 同一业务操作重复执行多次，预期效果与执行一次相同。每次返回的信息可以不同。 | [10.3 节](../10_operations/10.3_recovery.md) |
| 无人值守智能体 | unattended agent | 无需人实时监督，按事先约定的权限、验收标准和停止条件执行任务的智能体。需要审批的操作仍须等待批准。 | [11.3 节](../11_autonomy/11.3_unattended.md) |
| 软件工厂 | software factory | 团队共用的软件生产系统。多个智能体从任务队列领取工作，在 Harness 约束下完成编码和验证，改动按风险自动合并或交人审批，上线后的反馈再转成新任务。该词 20 世纪 60 年代已有，原指以标准化流程组织程序员开发。 | [11.3 节](../11_autonomy/11.3_unattended.md) |
