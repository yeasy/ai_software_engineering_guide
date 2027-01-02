## 参考文献

### 第一部分：范式倒置

1. [Demirer、Musolff、Yang，Writing Code vs. Shipping Code，NBER 工作论文 35275，2026 年 9 月修订](https://www.nber.org/papers/w35275)　[前言](../README.md)　[论文表 6 和附录 C.4.8](https://www.mertdemirer.com/Papers/Demirer_Writing_vs_shipping_code.pdf)　每位开发者每周的提交次数累计增加约 240%。在其近 12 周提交过代码的仓库中，当周有发布记录的仓库数增加约 30%。同一仓库一周内发布多次只计一次。研究未单独估算异步智能体对发布的影响

2. [From Code Completion to Agentic Development](https://link.springer.com/article/10.1007/s41019-026-00371-9)　[第一章导读](../01_intro/README.md)

3. [Chen、Stratton，Artificial Intelligence in the Firm: Bottlenecks in Software Production，工作论文](https://fion.ac/jellyfish.pdf)　[1.1](../01_intro/1.1_bottleneck.md)　1.1 引用数据：655 家企业

4. [DORA，State of AI-assisted Software Development 2025](https://dora.dev/research/2025/dora-report/)　[1.1](../01_intro/1.1_bottleneck.md)

5. [METR，Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)　[1.2](../01_intro/1.2_cycle_time.md)　1.2 引用数据：自我评估提速 20%，实际耗时增加 19%

6. [METR，We are Changing our Developer Productivity Experiment Design，2026 年 2 月](https://metr.org/blog/2026-02-24-uplift-update/)　[1.2](../01_intro/1.2_cycle_time.md)

7. [DORA，DORA's Software Delivery Performance Metrics](https://dora.dev/guides/dora-metrics/)　[1.2](../01_intro/1.2_cycle_time.md)

8. [Anthropic，How AI Is Transforming Work at Anthropic](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic)　[1.3](../01_intro/1.3_roles.md)

9. [Anthropic，How AI Assistance Impacts the Formation of Coding Skills](https://www.anthropic.com/research/AI-assistance-coding-skills)　[1.4](../01_intro/1.4_team.md)、[12.3](../12_organization/12.3_comprehension_pipeline.md)　1.4、12.3 引用数据：52 名工程师，测验平均得分 50% 与 67%

10. [Addy Osmani，Comprehension Debt: The Hidden Cost of AI Generated Code](https://addyosmani.com/blog/comprehension-debt/)　[1.4](../01_intro/1.4_team.md)、[12.3](../12_organization/12.3_comprehension_pipeline.md)

11. [DORA，Clear and Communicated AI Stance](https://dora.dev/capabilities/clear-and-communicated-ai-stance/)　[1.4](../01_intro/1.4_team.md)、[12.3](../12_organization/12.3_comprehension_pipeline.md)

12. [GitClear，AI Copilot Code Quality: 2025 Data Suggests 4x Growth in Code Clones](https://www.gitclear.com/ai_assistant_code_quality_2025_research)　[2.3](../02_economics/2.3_entropy.md)　2.3 引用数据：2024 年复制粘贴占比首次超过移动代码

13. [GitClear，The Maintainability Gap: AI Code Quality in 2026](https://www.gitclear.com/the_ai_code_quality_maintainability_gap)　[2.3](../02_economics/2.3_entropy.md)　原文数据：2022 年至 2026 年上半年，移动代码占比从 21% 降至 3.8%，复制粘贴占比从 9.4% 升至 15.7%；2 周内返工率比 2023 年高 15%；统计 6.23 亿处代码变更

14. [Echoes of AI: Investigating the Downstream Effects of AI Assistants on Software Maintainability](https://arxiv.org/abs/2507.00788)　[2.3](../02_economics/2.3_entropy.md)　原文数据：151 名参与者的两阶段受控实验，接手者的完成时间与代码质量无显著差异

15. [OpenAI，Harness engineering](https://openai.com/index/harness-engineering/)　[2.3](../02_economics/2.3_entropy.md)、[4.3](../04_architecture/4.3_repo_knowledge.md)、[6.1](../06_harness/6.1_checks_over_prompts.md)、[6.4](../06_harness/6.4_checkpoints_traces.md)　2.3 引用数据：每周五（20% 的工时）用于清理，清理 PR 大多一分钟内审完

### 第二部分：意图与架构

16. [Michael Nygard，Documenting Architecture Decisions，2011](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)　[3.2](../03_intent/3.2_design_adr.md)

17. [GitHub，Spec Kit](https://github.com/github/spec-kit)　[3.3](../03_intent/3.3_spec_plan.md)

18. [Kiro，Feature Specs](https://kiro.dev/docs/specs/feature-specs/)　[3.3](../03_intent/3.3_spec_plan.md)

19. [Cursor（现名 Grok Build），Best Practices for Coding with Agents](https://cursor.com/blog/agent-best-practices)　[3.3](../03_intent/3.3_spec_plan.md)

20. [Thoughtworks 技术雷达，Grilling](https://www.thoughtworks.com/radar/techniques/grilling)　[Matt Pocock，Grilling Skill](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)　[3.3](../03_intent/3.3_spec_plan.md)

21. [Spec-Driven Development as Prescribed and as Practiced](https://arxiv.org/abs/2608.25202)　[3.4](../03_intent/3.4_changes.md)

22. [Chroma，Context Rot](https://www.trychroma.com/research/context-rot)　[LOCA-bench: Benchmarking Language Agents Under Controllable and Extreme Context Growth](https://arxiv.org/abs/2602.07962)　[4.1](../04_architecture/4.1_context_boundary.md)

23. [AGENTS.md](https://agents.md/)　[4.3](../04_architecture/4.3_repo_knowledge.md)

24. [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)　[4.3](../04_architecture/4.3_repo_knowledge.md)、[9.4](../09_evals/9.4_experiments.md)　9.4 引用数据：使用模型生成的仓库说明，两套评测集上的推理成本平均分别增加 20% 和 23%，任务成功率均未显著提高（原文 4.2 节）

25. [Agent Skills，Specification](https://agentskills.io/specification)　[4.3](../04_architecture/4.3_repo_knowledge.md)

26. [SkillsBench](https://arxiv.org/abs/2602.12670)　[4.3](../04_architecture/4.3_repo_knowledge.md)、[9.4](../09_evals/9.4_experiments.md)　原文数据：精选技能使平均通过率从 33.9% 升至 50.5%（8 个领域、87 项任务）

27. [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401)　[4.3](../04_architecture/4.3_repo_knowledge.md)、[9.4](../09_evals/9.4_experiments.md)　4.3、9.4 引用数据：98 个技能中 92 个没有统计上显著的效果

28. [Thoughtworks 技术雷达，Agent Skill Cognitive Surrender](https://www.thoughtworks.com/radar/techniques/agent-skill-cognitive-surrender)　[4.3](../04_architecture/4.3_repo_knowledge.md)

29. [Lost in Context Compaction: When LLM Systems Drop Side Constraints](https://arxiv.org/abs/2608.11242)　[4.3](../04_architecture/4.3_repo_knowledge.md)　4.3 引用数据：压缩后平均只保留 17% 的用户约束；邮箱实验中 100 次会话有 30 次未经批准删除邮件；单独提取约束后保留率超过 90%

30. [Amazon，Correcting the Financial Times report about recent Amazon.com service incidents and AI](https://www.aboutamazon.com/news/company-news/amazon-outage-ai-financial-times-correction)　[4.3](../04_architecture/4.3_repo_knowledge.md)

31. [Google，Agent Distraction](https://developers.googleblog.com/agent-distraction/)　[4.3](../04_architecture/4.3_repo_knowledge.md)　读取过文件的会话中，13% 遇到引用缺陷单的注释。遇到这类注释时，6% 的情况会引发后续行动。其中 83% 未经开发者要求，这些行动中有 41% 追查的是已关闭的工单。擅自追查的会话多用 70% 的步骤和 77% 的 token

32. [RFC 4180，Common Format and MIME Type for CSV Files](https://www.rfc-editor.org/rfc/rfc4180.html)　[4.4](../04_architecture/4.4_dependencies_retire.md)

33. [Spotify Engineering，1,500+ PRs Later: Spotify's Journey with Our Background Coding Agent（Honk, Part 1）](https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1)　[5.4](../05_legacy/5.4_bulk_migration.md)　5.4 引用数据：单个升级脚本超过 20,000 行

34. [Airbnb Tech，Accelerating Large-Scale Test Migration with LLMs](https://airbnb.tech/infrastructure/accelerating-large-scale-test-migration-with-llms/)　[5.4](../05_legacy/5.4_bulk_migration.md)　5.4 引用数据：近 3,500 个测试文件，自动完成率从 75% 升至 97%，全程 6 周

35. [Spotify Engineering，Background Coding Agents: Supercharging Downstream Consumer Dataset Migrations（Honk, Part 4）](https://engineering.atspotify.com/2026/4/background-coding-agents-dataset-migrations-honk-part-4)　[5.4](../05_legacy/5.4_bulk_migration.md)

36. [How is Google Using AI for Internal Code Migrations?](https://arxiv.org/abs/2501.06972)　[5.4](../05_legacy/5.4_bulk_migration.md)　5.4 引用数据：JUnit3 迁移到 JUnit4 时，约 87% 的 AI 生成代码未经修改即提交

37. [Spotify Engineering，Background Coding Agents: Predictable Results Through Strong Feedback Loops（Honk, Part 3）](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3)　[InfoQ，Rewriting All of Spotify's Code Base, All the Time（团队后来撤掉模型裁判）](https://www.infoq.com/presentations/spotify-ai-codebase-migration-agent/)　[5.4](../05_legacy/5.4_bulk_migration.md)　在数千次智能体会话中，模型裁判否决了约四分之一

### 第三部分：约束与验证

38. [Claude Code，Hooks reference](https://code.claude.com/docs/en/hooks)　[6.1](../06_harness/6.1_checks_over_prompts.md)

39. [GitHub Docs，About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)　[6.1](../06_harness/6.1_checks_over_prompts.md)

40. [Thoughtworks 技术雷达，Feedback Flywheel](https://www.thoughtworks.com/radar/techniques/feedback-flywheel)　[6.1](../06_harness/6.1_checks_over_prompts.md)

41. [Anthropic，Writing effective tools for AI agents](https://www.anthropic.com/research/writing-tools-for-agents)　[6.2](../06_harness/6.2_tools_loops.md)

42. [MCP，What is the Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro)　[6.2](../06_harness/6.2_tools_loops.md)

43. [Stripe，Minions: Stripe's One-Shot, End-to-End Coding Agents（第二篇）](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)　[6.2](../06_harness/6.2_tools_loops.md)　6.2 引用数据：近 500 个内部工具，最多 2 轮持续集成

44. [Microsoft，Ten Months with Copilot Coding Agent in dotnet/runtime](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)　[6.2](../06_harness/6.2_tools_loops.md)、[8.1](../08_multi_agent/8.1_when_single.md)、[11.3](../11_autonomy/11.3_unattended.md)　引用数据：配置环境前后的合入率为 38.1% 与 69%；878 个 PR 按任务类型的合入率：清理 84.7%、测试 75.6%、修缺陷 69.4%、新功能 64.5%、性能 54.5%（合入率只计已合入和已关闭的 PR）

45. [Addy Osmani，Practical Loop Engineering](https://addyosmani.com/blog/practical-loop-engineering/)　[6.2](../06_harness/6.2_tools_loops.md)

46. [Anthropic，Beyond permission prompts: making Claude Code more secure and autonomous](https://www.anthropic.com/research/claude-code-sandboxing)　[Jer Crane，The PocketOS incident](https://x.com/lifeof_jer/status/2048103471019434248)　[Railway，Your AI wants to nuke your database. Guardrails fix that.](https://blog.railway.com/p/your-ai-wants-to-nuke-your-database)　[Tom's Hardware，Victim of AI agent that deleted company's entire database gets their data back](https://www.tomshardware.com/tech-industry/artificial-intelligence/victim-of-ai-agent-that-deleted-companys-entire-database-gets-their-data-back-cloud-provider-recovers-critical-files-and-broadens-its-48-hour-delayed-delete-policy)　[6.3](../06_harness/6.3_sandbox_injection.md)

47. [Simon Willison，The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)　[6.3](../06_harness/6.3_sandbox_injection.md)

48. [OWASP，Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)　[OWASP，ASI03: Identity and Privilege Abuse](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/)　[Agent Data Injection Attacks are Realistic Threats to AI Agents](https://arxiv.org/abs/2607.05120)　[Who Is Prompt-Injecting Coding Agents?](https://arxiv.org/abs/2611.28763)　[6.3](../06_harness/6.3_sandbox_injection.md)、[11.2](../11_autonomy/11.2_permissions.md)

49. [Claude Code，Bash sandboxing overview](https://code.claude.com/docs/en/sandboxing)　[6.3](../06_harness/6.3_sandbox_injection.md)

50. [Git，git-stash Documentation](https://git-scm.com/docs/git-stash)　[6.4](../06_harness/6.4_checkpoints_traces.md)

51. [Claude Code，Checkpointing](https://code.claude.com/docs/en/checkpointing)　[6.4](../06_harness/6.4_checkpoints_traces.md)

52. [Meta，Diff Risk Score: AI-Driven Risk-Aware Software Development](https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/)　[Automating Low-Risk Code Review at Meta](https://arxiv.org/abs/2605.30208)　[7.1](../07_verification/7.1_review_crisis.md)

53. [Addy Osmani，Agentic Code Review](https://addyosmani.com/blog/agentic-code-review/)　[7.1](../07_verification/7.1_review_crisis.md)

54. [Photoroom，The Good, the Bad, and the Ugly of Our Agentic Coding Factory](https://www.photoroom.com/inside-photoroom/the-good-the-bad-and-the-ugly-of-our-agentic-coding-factory)　[PostgreSQL, Row-Level Locks](https://www.postgresql.org/docs/current/explicit-locking.html#LOCKING-ROWS)　[PostgreSQL, Serialization Failure Handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html)　[7.2](../07_verification/7.2_independent_acceptance.md)　7.2 引用数据：部分 API 用户的服务中断 24 分钟

55. [PITest，Mutation Testing Basic Concepts](https://pitest.org/quickstart/basic_concepts/)　[7.2](../07_verification/7.2_independent_acceptance.md)

56. [OpenAI，Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)　[SWE-Bench Pro V2: A Cleaner, Harder-to-Game Coding Benchmark](https://arxiv.org/abs/2610.24206)　[7.2](../07_verification/7.2_independent_acceptance.md)、[9.1](../09_evals/9.1_benchmarks.md)　9.1 引用数据：SWE-Bench Pro 约 30% 的题目有缺陷

57. [Hypothesis，Stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html)　[7.2](../07_verification/7.2_independent_acceptance.md)

58. [Thoughtworks 技术雷达，Mutation Testing](https://www.thoughtworks.com/radar/techniques/mutation-testing)　[7.2](../07_verification/7.2_independent_acceptance.md)

59. [Are Coding Agents Generating Over-Mocked Tests?](https://arxiv.org/abs/2602.00409)　[7.2](../07_verification/7.2_independent_acceptance.md)　原文数据：修改测试的提交中，智能体有 36% 加入了 mock，非智能体为 26%

60. [Evaluating Test-Suite Reduction in Real Software Evolution](https://doi.org/10.1145/3213846.3213875)　[7.2](../07_verification/7.2_independent_acceptance.md)　原文表 3 排除了只有新增测试失败的构建。用基于覆盖率的贪心算法精简测试，并假定不同的失败用例对应不同的缺陷，平均有 52.2% 的失败构建会漏检至少一个缺陷

61. [Pact](https://pact.io/)　[7.3](../07_verification/7.3_contracts_regression.md)

62. [Git，git-bisect Documentation](https://git-scm.com/docs/git-bisect)　[7.3](../07_verification/7.3_contracts_regression.md)

63. [GOV.UK，Button](https://design-system.service.gov.uk/components/button/)　[7.4](../07_verification/7.4_ui_acceptance.md)

64. [W3C，Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)　[W3C，Focus Not Obscured (Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-enhanced.html)　[7.4](../07_verification/7.4_ui_acceptance.md)

65. [Storybook，Visual tests](https://storybook.js.org/docs/writing-tests/visual-testing)　[7.4](../07_verification/7.4_ui_acceptance.md)

66. [Plans They Abandon, Reports They Author: The Narrative Layer of Autonomous Agents](https://arxiv.org/abs/2609.12205)　[7.5](../07_verification/7.5_risk_review.md)　7.5 引用数据：5,115 次同时有汇报和操作日志的会话，汇报平均提到 9.4% 的操作

67. [Uber，Running a Software Factory Efficiently at Uber Scale](https://www.uber.com/us/en/blog/efficient-software-factory/)　[7.5](../07_verification/7.5_risk_review.md)、[9.4](../09_evals/9.4_experiments.md)　9.4 引用数据：100 多个工具的说明占 5 万到 7 万 token；脚本方式节省一半以上 token；单次会话费用较峰值下降 52%

68. [Kiro，Keeping a Software Factory Stable at 1,000 PRs a Week](https://kiro.dev/blog/software-factory-stability/)　[7.5](../07_verification/7.5_risk_review.md)、[11.3](../11_autonomy/11.3_unattended.md)

69. [DORA，Working in Small Batches](https://dora.dev/capabilities/working-in-small-batches/)　[7.5](../07_verification/7.5_risk_review.md)

70. [SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks](https://arxiv.org/abs/2603.24755)　[7.5](../07_verification/7.5_risk_review.md)　7.5 引用数据（第 2 版）：36 道题、15 个模型，结构侵蚀在 77% 的运行中上升，冗余占比在 75.5% 的运行中上升

71. [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893)　[8.1](../08_multi_agent/8.1_when_single.md)　8.1 引用数据：隐藏测试通过率提高约 1 到 5 个百分点，费用最高 3.8 倍

72. [CooperBench](https://arxiv.org/abs/2601.13295)　[8.1](../08_multi_agent/8.1_when_single.md)　8.1 引用数据：协作时成功率平均低 30%

73. [Anthropic，Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/research/building-c-compiler)　[8.1](../08_multi_agent/8.1_when_single.md)、[8.2](../08_multi_agent/8.2_task_split.md)　8.1 引用数据：16 个智能体修复同一个 bug 并互相覆盖

74. [Cursor，Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents)　[8.1](../08_multi_agent/8.1_when_single.md)、[8.2](../08_multi_agent/8.2_task_split.md)　8.1 引用数据：20 个智能体的吞吐相当于两三个

75. [Cognition，Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working)　[8.1](../08_multi_agent/8.1_when_single.md)

76. [ShiJie Xie，面向人类注意力的 Harness 工程：拆解 MiniMax Bunny 的核心机制](https://x.com/Shijie_MiniMax/status/2135958034560291222)　[8.1](../08_multi_agent/8.1_when_single.md)、[8.2](../08_multi_agent/8.2_task_split.md)、[11.3](../11_autonomy/11.3_unattended.md)

77. [GitHub，Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)　[8.4](../08_multi_agent/8.4_merge_queue.md)

78. [SLSA，Provenance](https://slsa.dev/spec/v1.2/provenance)　[8.4](../08_multi_agent/8.4_merge_queue.md)、[11.4](../11_autonomy/11.4_accountability.md)

79. [OpenAI，Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)　[9.1](../09_evals/9.1_benchmarks.md)　9.1 引用数据：500 道经人工确认的题目

80. [METR，Many SWE-bench-Passing PRs Would Not Be Merged into Main](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)　[9.1](../09_evals/9.1_benchmarks.md)　9.1 引用数据：4 位维护者复核了 296 份补丁。按附录 A1 的五组数据合计，通过自动评分的 265 份中约六成仍需修改。另有 31 份未通过自动评分（附录 A3）

81. [Anthropic，Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)　[9.1](../09_evals/9.1_benchmarks.md)、[9.2](../09_evals/9.2_dataset.md)、[9.3](../09_evals/9.3_grading_diagnosis.md)、[9.4](../09_evals/9.4_experiments.md)

82. [SWE-bench，GitHub Repository](https://github.com/SWE-bench/SWE-bench)　[9.2](../09_evals/9.2_dataset.md)

83. [Trustworthiness of Coding Agents](https://arxiv.org/abs/2612.11858)　[9.3](../09_evals/9.3_grading_diagnosis.md)

84. [Anthropic，Measuring AI agent autonomy in practice](https://www.anthropic.com/research/measuring-agent-autonomy)　[9.3](../09_evals/9.3_grading_diagnosis.md)、[11.1](../11_autonomy/11.1_ask_or_check.md)

85. [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)　[Judging the Judges](https://arxiv.org/abs/2604.23178)　[9.3](../09_evals/9.3_grading_diagnosis.md)

86. [Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198)　[9.3](../09_evals/9.3_grading_diagnosis.md)

87. [Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations](https://arxiv.org/abs/2411.00640)　[9.4](../09_evals/9.4_experiments.md)

88. [On the Impact of AGENTS.md Files](https://arxiv.org/abs/2601.20404)　[9.4](../09_evals/9.4_experiments.md)　原文数据：运行耗时中位数降低 28.64%，输出 token 中位数降低 16.58%（10 个仓库、124 个 PR）

89. [OpenAI，Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)　[9.5](../09_evals/9.5_model_migration.md)

### 第四部分：放手与组织

90. [Google SRE Workbook，Canarying Releases](https://sre.google/workbook/canarying-releases/)　[10.1](../10_operations/10.1_rollout.md)

91. [Google SRE，AI in SRE: How Google is Engineering the Future of Reliable Operations](https://sre.google/resources/practices-and-processes/ai-engineering-reliable-operations/)　[10.2](../10_operations/10.2_debugging.md)

92. [ORCA-bench: How Ready Are Language Model Agents for Oncall?](https://arxiv.org/abs/2607.28545)　[10.2](../10_operations/10.2_debugging.md)　第 3 版表 J.4 中，找全根因的比例在 316 道中等难度题上最高为 25.3%，在 280 道高难度题上最高为 10.0%。合计各难度的 884 道事故题，模型列出根因却无一命中的比例为 7.2% 至 40.2%（表 J.1、式 2）

93. [Google SRE，Postmortem Culture](https://sre.google/sre-book/postmortem-culture/)　[10.4](../10_operations/10.4_incident_to_defense.md)

94. [GitHub Actions，Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)　[11.2](../11_autonomy/11.2_permissions.md)

95. [GitHub，About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)　[11.2](../11_autonomy/11.2_permissions.md)

96. [OpenAI，Guardrails and human review](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals)　[11.2](../11_autonomy/11.2_permissions.md)

97. [AWS，Ensuring Idempotency in Amazon EC2 API Requests](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html)　[11.2](../11_autonomy/11.2_permissions.md)

98. [Stripe API，Idempotent requests](https://docs.stripe.com/api/idempotent_requests)　[Stripe，Advanced error handling](https://docs.stripe.com/error-low-level)　[11.2](../11_autonomy/11.2_permissions.md)

99. [Anthropic，Best Practices for Claude Code](https://code.claude.com/docs/en/best-practices)　[11.3](../11_autonomy/11.3_unattended.md)

100. [GitHub Docs，Risks and Mitigations for GitHub Copilot Cloud Agent](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations)　[11.3](../11_autonomy/11.3_unattended.md)

101. [GitHub Docs，Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)　[GitHub Changelog，Copilot code review can now approve pull requests](https://blog.github.com/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/)　[11.2](../11_autonomy/11.2_permissions.md)、[11.3](../11_autonomy/11.3_unattended.md)

102. [Thoughtworks 技术雷达，Unattended Overnight Agentic Builds](https://www.thoughtworks.com/radar/techniques/unattended-overnight-agentic-builds)　[11.3](../11_autonomy/11.3_unattended.md)

103. [Addy Osmani，Software Factories, Light and Dark](https://addyosmani.com/blog/software-factories/)　[Cusumano，Factory Concepts and Practices in Software Development: An Historical Overview](https://dspace.mit.edu/handle/1721.1/47992)　[11.3](../11_autonomy/11.3_unattended.md)

104. [(When) Should a Software Factory be Lights-off? Benchmarking Code Review Agents on Bug Detection](https://arxiv.org/abs/2610.13668)　[11.3](../11_autonomy/11.3_unattended.md)　11.3 引用数据（第 1 版）：98 个开源仓库的 1,000 个评审任务，最好的智能体用前 5 条意见找出 71.9% 的缺陷；另有企业私有仓库的 800 个任务，成绩最多下降 25.5%

105. [Linux 内核文档，AI Coding Assistants](https://docs.kernel.org/process/coding-assistants.html)　[11.4](../11_autonomy/11.4_accountability.md)

106. [Linux 内核文档，Kernel Guidelines for Tool-Generated Content](https://docs.kernel.org/process/generated-content.html)　[Gentoo，AI policy](https://wiki.gentoo.org/wiki/Project:Council/AI_policy)　[11.4](../11_autonomy/11.4_accountability.md)

107. [GitHub Docs，GitHub Copilot in IDEs（代码引用部分）](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-in-ides)　[11.4](../11_autonomy/11.4_accountability.md)

108. [OpenSSF，Security-Focused Guide for AI Code Assistant Instructions](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions)　[Veracode，GenAI Code Security Fall 2026](https://www.veracode.com/blog/fall-2026-genai-code-security/)　[11.4](../11_autonomy/11.4_accountability.md)

109. [GOV.UK，Understand users and their needs](https://www.gov.uk/service-manual/service-standard/point-1-understand-user-needs)　[12.2](../12_organization/12.2_team_roles.md)
