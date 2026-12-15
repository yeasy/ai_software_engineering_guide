# Summary

- [AI 时代的软件工程](README.md)

## 第一部分：范式倒置

- [第一章：写代码不再是瓶颈](01_intro/README.md)
  - [1.1 交付瓶颈的转移](01_intro/1.1_bottleneck.md)
  - [1.2 缩短交付周期](01_intro/1.2_cycle_time.md)
  - [1.3 工程师还要做什么](01_intro/1.3_roles.md)
  - [1.4 代码由 AI 生成，人仍须读懂](01_intro/1.4_team.md)
  - [本章小结](01_intro/summary.md)

- [第二章：零成本代码下的工程经济学](02_economics/README.md)
  - [2.1 一次性软件与长期系统](02_economics/2.1_two_quadrants.md)
  - [2.2 哪些旧原则失效了，哪些更值钱](02_economics/2.2_cost_shift.md)
  - [2.3 AI 时代的系统熵增](02_economics/2.3_entropy.md)
  - [2.4 局部最优与全局代价](02_economics/2.4_abstraction.md)
  - [本章小结](02_economics/summary.md)

## 第二部分：意图与架构

- [第三章：把隐性知识写成可验证的意图](03_intent/README.md)
  - [3.1 写给人的文档，智能体读不懂](03_intent/3.1_requirements.md)
  - [3.2 设计文档与架构决策记录](03_intent/3.2_design_adr.md)
  - [3.3 规格、业务不变式与先审计划](03_intent/3.3_spec_plan.md)
  - [3.4 需求变更与单一事实来源](03_intent/3.4_changes.md)
  - [本章小结](03_intent/summary.md)

- [第四章：面向智能体的代码库与系统架构](04_architecture/README.md)
  - [4.1 上下文边界就是架构边界](04_architecture/4.1_context_boundary.md)
  - [4.2 用类型系统与编译器消灭非法状态](04_architecture/4.2_types_invariants.md)
  - [4.3 仓库地图、按需技能与跨会话交接](04_architecture/4.3_repo_knowledge.md)
  - [4.4 依赖治理与安全退场](04_architecture/4.4_dependencies_retire.md)
  - [本章小结](04_architecture/summary.md)

- [第五章：在存量系统中引入智能体](05_legacy/README.md)
  - [5.1 为什么绿地经验在老系统里会失灵](05_legacy/5.1_brownfield.md)
  - [5.2 先考古，再动手](05_legacy/5.2_archaeology.md)
  - [5.3 隔离改造与渐进替换](05_legacy/5.3_incremental.md)
  - [5.4 规则做批量，智能体处理长尾](05_legacy/5.4_bulk_migration.md)
  - [本章小结](05_legacy/summary.md)

## 第三部分：验证与演进

- [第六章：Harness：把约束写进运行环境](06_harness/README.md)
  - [6.1 说明会漏读，检查必执行](06_harness/6.1_checks_over_prompts.md)
  - [6.2 为智能体设计工具与反馈回路](06_harness/6.2_tools_loops.md)
  - [6.3 沙箱、凭据与提示注入防线](06_harness/6.3_sandbox_injection.md)
  - [6.4 退路与执行轨迹](06_harness/6.4_checkpoints_traces.md)
  - [本章小结](06_harness/summary.md)

- [第七章：分层验证与代码评审的重构](07_verification/README.md)
  - [7.1 人工逐行评审为什么失效了](07_verification/7.1_review_crisis.md)
  - [7.2 独立验收与防“自欺测试”](07_verification/7.2_independent_acceptance.md)
  - [7.3 影响分析、契约与回归防线](07_verification/7.3_contracts_regression.md)
  - [7.4 端到端与页面验收](07_verification/7.4_ui_acceptance.md)
  - [7.5 按风险分级的现代代码评审](07_verification/7.5_risk_review.md)
  - [本章小结](07_verification/summary.md)

- [第八章：多智能体协作与并行集成](08_multi_agent/README.md)
  - [8.1 什么时候一个智能体就够了](08_multi_agent/8.1_when_single.md)
  - [8.2 按可独立验收的边界拆分任务](08_multi_agent/8.2_task_split.md)
  - [8.3 工作区之外的隔离](08_multi_agent/8.3_isolation.md)
  - [8.4 高频并发下的合并队列与集成验收](08_multi_agent/8.4_merge_queue.md)
  - [本章小结](08_multi_agent/summary.md)

- [第九章：用真实任务评测与选型](09_evals/README.md)
  - [9.1 公开榜单只能粗筛，团队任务才算数](09_evals/9.1_benchmarks.md)
  - [9.2 构建轻量、防泄露的团队评测集](09_evals/9.2_dataset.md)
  - [9.3 可靠评分与失误归因](09_evals/9.3_grading_diagnosis.md)
  - [9.4 对比实验与稳定性判断](09_evals/9.4_experiments.md)
  - [9.5 模型升级与低风险迁移](09_evals/9.5_model_migration.md)
  - [本章小结](09_evals/summary.md)

## 第四部分：放手与组织

- [第十章：AI 时代的发布、排障与误操作恢复](10_operations/README.md)
  - [10.1 面向高速 AI 变更的渐进发布](10_operations/10.1_rollout.md)
  - [10.2 没人手写过代码，线上故障怎么查](10_operations/10.2_debugging.md)
  - [10.3 批量误操作的止血与选择性恢复](10_operations/10.3_recovery.md)
  - [10.4 把每次生产事故沉淀为防线](10_operations/10.4_incident_to_defense.md)
  - [本章小结](10_operations/summary.md)

- [第十一章：渐进授权、无人值守与工程责任](11_autonomy/README.md)
  - [11.1 自查还是请示](11_autonomy/11.1_ask_or_check.md)
  - [11.2 权限分级、不可逆操作与幂等恢复](11_autonomy/11.2_permissions.md)
  - [11.3 迈向无人值守](11_autonomy/11.3_unattended.md)
  - [11.4 署名、许可与最终责任归属](11_autonomy/11.4_accountability.md)
  - [本章小结](11_autonomy/summary.md)

- [第十二章：AI 时代的研发组织与工程素养](12_organization/README.md)
  - [12.1 端到端贯通：一次完整交付的人机分工](12_organization/12.1_end_to_end.md)
  - [12.2 团队分工的重组](12_organization/12.2_team_roles.md)
  - [12.3 对抗组织级理解债与人才培养断层](12_organization/12.3_comprehension_pipeline.md)
  - [12.4 重新定义软件工程师的价值](12_organization/12.4_craft.md)
  - [本章小结](12_organization/summary.md)

---

- [附录](appendix/README.md)
  - [配套项目与练习索引](appendix/practice.md)
  - [术语表](appendix/glossary.md)
  - [参考文献](appendix/references.md)
