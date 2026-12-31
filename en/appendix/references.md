## References

### Part I · The Shifting Bottleneck

1. [Demirer, Musolff, and Yang, Writing Code vs. Shipping Code, NBER Working Paper 35275, revised September 2026](https://www.nber.org/papers/w35275) · [Preface](../README.md) · [Table 6 and Appendix C.4.8](https://www.mertdemirer.com/Papers/Demirer_Writing_vs_shipping_code.pdf) · The estimated cumulative gain in weekly commits per developer was 240%. For each developer, the researchers tracked repositories they had committed to over a rolling 12-week window. The number of those repositories with at least one release in the current week rose by about 30%. The study could not isolate the effect of asynchronous agents on releases.

2. [From Code Completion to Agentic Development](https://link.springer.com/article/10.1007/s41019-026-00371-9) · [Chapter 1](../01_intro/README.md)

3. [Chen and Stratton, Artificial Intelligence in the Firm: Bottlenecks in Software Production, working paper](https://fion.ac/jellyfish.pdf) · [1.1](../01_intro/1.1_bottleneck.md) · Data in 1.1: 655 firms

4. [DORA, State of AI-assisted Software Development 2025](https://dora.dev/research/2025/dora-report/) · [1.1](../01_intro/1.1_bottleneck.md)

5. [METR, Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) · [1.2](../01_intro/1.2_cycle_time.md) · Data in 1.2: a perceived 20% speedup against a measured 19% slowdown

6. [METR, We are Changing our Developer Productivity Experiment Design, February 2026](https://metr.org/blog/2026-02-24-uplift-update/) · [1.2](../01_intro/1.2_cycle_time.md)

7. [DORA, DORA's Software Delivery Performance Metrics](https://dora.dev/guides/dora-metrics/) · [1.2](../01_intro/1.2_cycle_time.md)

8. [Anthropic, How AI Is Transforming Work at Anthropic](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) · [1.3](../01_intro/1.3_roles.md)

9. [Anthropic, How AI Assistance Impacts the Formation of Coding Skills](https://www.anthropic.com/research/AI-assistance-coding-skills) · [1.4](../01_intro/1.4_team.md), [12.3](../12_organization/12.3_comprehension_pipeline.md) · Data in 1.4 and 12.3: 52 engineers; average quiz scores of 50% and 67%

10. [Addy Osmani, Comprehension Debt: The Hidden Cost of AI Generated Code](https://addyosmani.com/blog/comprehension-debt/) · [1.4](../01_intro/1.4_team.md), [12.3](../12_organization/12.3_comprehension_pipeline.md)

11. [DORA, Clear and Communicated AI Stance](https://dora.dev/capabilities/clear-and-communicated-ai-stance/) · [1.4](../01_intro/1.4_team.md), [12.3](../12_organization/12.3_comprehension_pipeline.md)

12. [GitClear, AI Copilot Code Quality: 2025 Data Suggests 4x Growth in Code Clones](https://www.gitclear.com/ai_assistant_code_quality_2025_research) · [2.3](../02_economics/2.3_entropy.md) · Data in 2.3: 2024 as the first year in which copied and pasted code exceeded moved code

13. [GitClear, The Maintainability Gap: AI Code Quality in 2026](https://www.gitclear.com/the_ai_code_quality_maintainability_gap) · [2.3](../02_economics/2.3_entropy.md) · Source data: from 2022 to the first half of 2026, moved code fell from 21% to 3.8% and copied and pasted code rose from 9.4% to 15.7%; two-week churn rose 15% from 2023; 623 million changes analyzed

14. [Echoes of AI: Investigating the Downstream Effects of AI Assistants on Software Maintainability](https://arxiv.org/abs/2507.00788) · [2.3](../02_economics/2.3_entropy.md) · Source data: a two-phase controlled experiment with 151 participants; no significant difference in completion time or code quality for the developers who took over

15. [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/) · [2.3](../02_economics/2.3_entropy.md), [4.3](../04_architecture/4.3_repo_knowledge.md), [6.1](../06_harness/6.1_checks_over_prompts.md), [6.4](../06_harness/6.4_checkpoints_traces.md) · Data in 2.3: every Friday (20% of the week) spent on cleanup; most cleanup PRs reviewed in under a minute

### Part II · Intent and Architecture

16. [Michael Nygard, Documenting Architecture Decisions, 2011](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [3.2](../03_intent/3.2_design_adr.md)

17. [GitHub, Spec Kit](https://github.com/github/spec-kit) · [3.3](../03_intent/3.3_spec_plan.md)

18. [Kiro, Feature Specs](https://kiro.dev/docs/specs/feature-specs/) · [3.3](../03_intent/3.3_spec_plan.md)

19. [Cursor (now Grok Build), Best Practices for Coding with Agents](https://cursor.com/blog/agent-best-practices) · [3.3](../03_intent/3.3_spec_plan.md)

20. [Thoughtworks Technology Radar, Grilling](https://www.thoughtworks.com/radar/techniques/grilling) · [Matt Pocock, Grilling Skill](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) · [3.3](../03_intent/3.3_spec_plan.md)

21. [Spec-Driven Development as Prescribed and as Practiced](https://arxiv.org/abs/2608.25202) · [3.4](../03_intent/3.4_changes.md)

22. [Chroma, Context Rot](https://www.trychroma.com/research/context-rot) · [LOCA-bench: Benchmarking Language Agents Under Controllable and Extreme Context Growth](https://arxiv.org/abs/2602.07962) · [4.1](../04_architecture/4.1_context_boundary.md)

23. [AGENTS.md](https://agents.md/) · [4.3](../04_architecture/4.3_repo_knowledge.md)

24. [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) · [4.3](../04_architecture/4.3_repo_knowledge.md), [9.4](../09_evals/9.4_experiments.md) · Data in 9.4: model-generated instructions raised average inference costs by 20% and 23% on the two benchmarks, with no significant gain in task success on either (paper, Section 4.2)

25. [Agent Skills, Specification](https://agentskills.io/specification) · [4.3](../04_architecture/4.3_repo_knowledge.md)

26. [SkillsBench](https://arxiv.org/abs/2602.12670) · [4.3](../04_architecture/4.3_repo_knowledge.md), [9.4](../09_evals/9.4_experiments.md) · Source data: curated skills raised the average pass rate from 33.9% to 50.5% (87 tasks in 8 domains)

27. [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) · [4.3](../04_architecture/4.3_repo_knowledge.md), [9.4](../09_evals/9.4_experiments.md) · Data in 4.3 and 9.4: 92 of 98 skills had no statistically significant effect

28. [Thoughtworks Technology Radar, Agent Skill Cognitive Surrender](https://www.thoughtworks.com/radar/techniques/agent-skill-cognitive-surrender) · [4.3](../04_architecture/4.3_repo_knowledge.md)

29. [Lost in Context Compaction: When LLM Systems Drop Side Constraints](https://arxiv.org/abs/2608.11242) · [4.3](../04_architecture/4.3_repo_knowledge.md) · Data in 4.3: 17% of user constraints retained on average after compaction; email deleted without approval in 30 of 100 sessions; more than 90% retained when constraints were extracted separately

30. [Amazon, Correcting the Financial Times report about recent Amazon.com service incidents and AI](https://www.aboutamazon.com/news/company-news/amazon-outage-ai-financial-times-correction) · [4.3](../04_architecture/4.3_repo_knowledge.md)

31. [Google, Agent Distraction](https://developers.googleblog.com/agent-distraction/) · [4.3](../04_architecture/4.3_repo_knowledge.md) · Agents encountered a bug reference in 13% of sessions that read files. They acted on 6% of encounters. Of these actions, 83% were unprompted and 41% of the unprompted actions pursued closed tickets. Sessions with unprompted detours took 70% more steps and used 77% more tokens.

32. [RFC 4180, Common Format and MIME Type for CSV Files](https://www.rfc-editor.org/rfc/rfc4180.html) · [4.4](../04_architecture/4.4_dependencies_retire.md)

33. [Spotify Engineering, 1,500+ PRs Later: Spotify's Journey with Our Background Coding Agent (Honk, Part 1)](https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1) · [5.4](../05_legacy/5.4_bulk_migration.md) · Data in 5.4: a single upgrade script of more than 20,000 lines

34. [Airbnb Tech, Accelerating Large-Scale Test Migration with LLMs](https://airbnb.tech/infrastructure/accelerating-large-scale-test-migration-with-llms/) · [5.4](../05_legacy/5.4_bulk_migration.md) · Data in 5.4: nearly 3,500 test files; automated completion rose from 75% to 97%; six weeks in total

35. [Spotify Engineering, Background Coding Agents: Supercharging Downstream Consumer Dataset Migrations (Honk, Part 4)](https://engineering.atspotify.com/2026/4/background-coding-agents-dataset-migrations-honk-part-4) · [5.4](../05_legacy/5.4_bulk_migration.md)

36. [How is Google Using AI for Internal Code Migrations?](https://arxiv.org/abs/2501.06972) · [5.4](../05_legacy/5.4_bulk_migration.md) · Data in 5.4: about 87% of AI-generated code committed without changes in the JUnit3 to JUnit4 migration

37. [Spotify Engineering, Background Coding Agents: Predictable Results Through Strong Feedback Loops (Honk, Part 3)](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3) · [InfoQ, Rewriting All of Spotify’s Code Base, All the Time (on removing the model judge)](https://www.infoq.com/presentations/spotify-ai-codebase-migration-agent/) · [5.4](../05_legacy/5.4_bulk_migration.md) · The model judge vetoed about a quarter of the thousands of agent sessions Spotify tracked.

### Part III · Constraints and Verification

38. [Claude Code, Hooks reference](https://code.claude.com/docs/en/hooks) · [6.1](../06_harness/6.1_checks_over_prompts.md)

39. [GitHub Docs, About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [6.1](../06_harness/6.1_checks_over_prompts.md)

40. [Thoughtworks Technology Radar, Feedback Flywheel](https://www.thoughtworks.com/radar/techniques/feedback-flywheel) · [6.1](../06_harness/6.1_checks_over_prompts.md)

41. [Anthropic, Writing effective tools for AI agents](https://www.anthropic.com/research/writing-tools-for-agents) · [6.2](../06_harness/6.2_tools_loops.md)

42. [MCP, What is the Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro) · [6.2](../06_harness/6.2_tools_loops.md)

43. [Stripe, Minions: Stripe's One-Shot, End-to-End Coding Agents (Part 2)](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2) · [6.2](../06_harness/6.2_tools_loops.md) · Data in 6.2: nearly 500 internal tools; at most two CI rounds

44. [Microsoft, Ten Months with Copilot Coding Agent in dotnet/runtime](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/) · [6.2](../06_harness/6.2_tools_loops.md), [8.1](../08_multi_agent/8.1_when_single.md), [11.3](../11_autonomy/11.3_unattended.md) · Data: merge rates of 38.1% before and 69% after environment setup; merge rates by task type across 878 PRs: cleanup 84.7%, testing 75.6%, bug fixes 69.4%, features 64.5%, performance 54.5% (counting only merged and closed PRs)

45. [Addy Osmani, Practical Loop Engineering](https://addyosmani.com/blog/practical-loop-engineering/) · [6.2](../06_harness/6.2_tools_loops.md)

46. [Anthropic, Beyond permission prompts: making Claude Code more secure and autonomous](https://www.anthropic.com/research/claude-code-sandboxing) · [Jer Crane, The PocketOS incident](https://x.com/lifeof_jer/status/2048103471019434248) · [Railway, Your AI wants to nuke your database. Guardrails fix that.](https://blog.railway.com/p/your-ai-wants-to-nuke-your-database) · [Tom's Hardware, Victim of AI agent that deleted company's entire database gets their data back](https://www.tomshardware.com/tech-industry/artificial-intelligence/victim-of-ai-agent-that-deleted-companys-entire-database-gets-their-data-back-cloud-provider-recovers-critical-files-and-broadens-its-48-hour-delayed-delete-policy) · [6.3](../06_harness/6.3_sandbox_injection.md)

47. [Simon Willison, The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) · [6.3](../06_harness/6.3_sandbox_injection.md)

48. [OWASP, Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) · [OWASP, ASI03: Identity and Privilege Abuse](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/) · [Agent Data Injection Attacks are Realistic Threats to AI Agents](https://arxiv.org/abs/2607.05120) · [Who Is Prompt-Injecting Coding Agents?](https://arxiv.org/abs/2611.28763) · [6.3](../06_harness/6.3_sandbox_injection.md), [11.2](../11_autonomy/11.2_permissions.md)

49. [Claude Code, Bash sandboxing overview](https://code.claude.com/docs/en/sandboxing) · [6.3](../06_harness/6.3_sandbox_injection.md)

50. [Git, git-stash Documentation](https://git-scm.com/docs/git-stash) · [6.4](../06_harness/6.4_checkpoints_traces.md)

51. [Claude Code, Checkpointing](https://code.claude.com/docs/en/checkpointing) · [6.4](../06_harness/6.4_checkpoints_traces.md)

52. [Meta, Diff Risk Score: AI-Driven Risk-Aware Software Development](https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/) · [Automating Low-Risk Code Review at Meta](https://arxiv.org/abs/2605.30208) · [7.1](../07_verification/7.1_review_crisis.md)

53. [Addy Osmani, Agentic Code Review](https://addyosmani.com/blog/agentic-code-review/) · [7.1](../07_verification/7.1_review_crisis.md)

54. [Photoroom, The Good, the Bad, and the Ugly of Our Agentic Coding Factory](https://www.photoroom.com/inside-photoroom/the-good-the-bad-and-the-ugly-of-our-agentic-coding-factory) · [PostgreSQL, Row-Level Locks](https://www.postgresql.org/docs/current/explicit-locking.html#LOCKING-ROWS) · [PostgreSQL, Serialization Failure Handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html) · [7.2](../07_verification/7.2_independent_acceptance.md) · Data in 7.2: 24 minutes of downtime for some API users

55. [PITest, Mutation Testing Basic Concepts](https://pitest.org/quickstart/basic_concepts/) · [7.2](../07_verification/7.2_independent_acceptance.md)

56. [OpenAI, Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) · [SWE-Bench Pro V2: A Cleaner, Harder-to-Game Coding Benchmark](https://arxiv.org/abs/2610.24206) · [7.2](../07_verification/7.2_independent_acceptance.md), [9.1](../09_evals/9.1_benchmarks.md) · Data in 9.1: about 30% of SWE-Bench Pro tasks are broken

57. [Hypothesis, Stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html) · [7.2](../07_verification/7.2_independent_acceptance.md)

58. [Thoughtworks Technology Radar, Mutation Testing](https://www.thoughtworks.com/radar/techniques/mutation-testing) · [7.2](../07_verification/7.2_independent_acceptance.md)

59. [Are Coding Agents Generating Over-Mocked Tests?](https://arxiv.org/abs/2602.00409) · [7.2](../07_verification/7.2_independent_acceptance.md) · Source data: 36% of agents’ test commits added mocks, compared with 26% for non-agents

60. [Evaluating Test-Suite Reduction in Real Software Evolution](https://doi.org/10.1145/3213846.3213875) · [7.2](../07_verification/7.2_independent_acceptance.md) · Table 3 excludes builds in which only new tests failed. With greedy, coverage-based test reduction and the assumption that each failing test exposed a distinct fault, reduced suites missed at least one fault in an average of 52.2% of the failed builds.

61. [Pact](https://pact.io/) · [7.3](../07_verification/7.3_contracts_regression.md)

62. [Git, git-bisect Documentation](https://git-scm.com/docs/git-bisect) · [7.3](../07_verification/7.3_contracts_regression.md)

63. [GOV.UK, Button](https://design-system.service.gov.uk/components/button/) · [7.4](../07_verification/7.4_ui_acceptance.md)

64. [W3C, Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) · [W3C, Focus Not Obscured (Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-enhanced.html) · [7.4](../07_verification/7.4_ui_acceptance.md)

65. [Storybook, Visual tests](https://storybook.js.org/docs/writing-tests/visual-testing) · [7.4](../07_verification/7.4_ui_acceptance.md)

66. [Plans They Abandon, Reports They Author: The Narrative Layer of Autonomous Agents](https://arxiv.org/abs/2609.12205) · [7.5](../07_verification/7.5_risk_review.md) · Data in 7.5: across 5,115 sessions with both a report and an action log, reports mentioned 9.4% of actions on average

67. [Uber, Running a Software Factory Efficiently at Uber Scale](https://www.uber.com/us/en/blog/efficient-software-factory/) · [7.5](../07_verification/7.5_risk_review.md), [9.4](../09_evals/9.4_experiments.md) · Data in 9.4: descriptions of 100+ tools took 50,000 to 70,000 tokens; scripting cut token use by more than half; cost per session fell 52% from its peak

68. [Kiro, Keeping a Software Factory Stable at 1,000 PRs a Week](https://kiro.dev/blog/software-factory-stability/) · [7.5](../07_verification/7.5_risk_review.md), [11.3](../11_autonomy/11.3_unattended.md)

69. [DORA, Working in Small Batches](https://dora.dev/capabilities/working-in-small-batches/) · [7.5](../07_verification/7.5_risk_review.md)

70. [SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks](https://arxiv.org/abs/2603.24755) · [7.5](../07_verification/7.5_risk_review.md) · Data in 7.5 (version 2): 36 problems and 15 models; structural erosion rose in 77% of runs and verbosity in 75.5%

71. [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893) · [8.1](../08_multi_agent/8.1_when_single.md) · Data in 8.1: hidden test pass rate up by about 1 to 5 percentage points at up to 3.8 times the cost

72. [CooperBench](https://arxiv.org/abs/2601.13295) · [8.1](../08_multi_agent/8.1_when_single.md) · Data in 8.1: success rates 30% lower on average when agents collaborate

73. [Anthropic, Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/research/building-c-compiler) · [8.1](../08_multi_agent/8.1_when_single.md), [8.2](../08_multi_agent/8.2_task_split.md) · Data in 8.1: 16 agents fixing the same bug and overwriting one another

74. [Cursor, Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents) · [8.1](../08_multi_agent/8.1_when_single.md), [8.2](../08_multi_agent/8.2_task_split.md) · Data in 8.1: 20 agents with the throughput of two or three

75. [Cognition, Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) · [8.1](../08_multi_agent/8.1_when_single.md)

76. [ShiJie Xie, Harness Engineering for Human Attention: The Core Mechanisms of MiniMax Bunny (in Chinese)](https://x.com/Shijie_MiniMax/status/2135958034560291222) · [8.1](../08_multi_agent/8.1_when_single.md), [8.2](../08_multi_agent/8.2_task_split.md), [11.3](../11_autonomy/11.3_unattended.md)

77. [GitHub, Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) · [8.4](../08_multi_agent/8.4_merge_queue.md)

78. [SLSA, Provenance](https://slsa.dev/spec/v1.2/provenance) · [8.4](../08_multi_agent/8.4_merge_queue.md), [11.4](../11_autonomy/11.4_accountability.md)

79. [OpenAI, Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) · [9.1](../09_evals/9.1_benchmarks.md) · Data in 9.1: 500 tasks validated by human annotators

80. [METR, Many SWE-bench-Passing PRs Would Not Be Merged into Main](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/) · [9.1](../09_evals/9.1_benchmarks.md) · Data in 9.1: four maintainers reviewed 296 patches. Across the five groups in Appendix A1, about 60% of the 265 patches that passed automated grading still needed changes. The other 31 failed automated grading (Appendix A3).

81. [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [9.1](../09_evals/9.1_benchmarks.md), [9.2](../09_evals/9.2_dataset.md), [9.3](../09_evals/9.3_grading_diagnosis.md), [9.4](../09_evals/9.4_experiments.md)

82. [SWE-bench, GitHub Repository](https://github.com/SWE-bench/SWE-bench) · [9.2](../09_evals/9.2_dataset.md)

83. [Trustworthiness of Coding Agents](https://arxiv.org/abs/2612.11858) · [9.3](../09_evals/9.3_grading_diagnosis.md)

84. [Anthropic, Measuring AI agent autonomy in practice](https://www.anthropic.com/research/measuring-agent-autonomy) · [9.3](../09_evals/9.3_grading_diagnosis.md), [11.1](../11_autonomy/11.1_ask_or_check.md)

85. [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) · [Judging the Judges](https://arxiv.org/abs/2604.23178) · [9.3](../09_evals/9.3_grading_diagnosis.md)

86. [Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198) · [9.3](../09_evals/9.3_grading_diagnosis.md)

87. [Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations](https://arxiv.org/abs/2411.00640) · [9.4](../09_evals/9.4_experiments.md)

88. [On the Impact of AGENTS.md Files](https://arxiv.org/abs/2601.20404) · [9.4](../09_evals/9.4_experiments.md) · Source data: median runtime down 28.64% and median output tokens down 16.58% (10 repositories, 124 pull requests)

89. [OpenAI, Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) · [9.5](../09_evals/9.5_model_migration.md)

### Part IV · Autonomy and Organization

90. [Google SRE Workbook, Canarying Releases](https://sre.google/workbook/canarying-releases/) · [10.1](../10_operations/10.1_rollout.md)

91. [Google SRE, AI in SRE: How Google is Engineering the Future of Reliable Operations](https://sre.google/resources/practices-and-processes/ai-engineering-reliable-operations/) · [10.2](../10_operations/10.2_debugging.md)

92. [ORCA-bench: How Ready Are Language Model Agents for Oncall?](https://arxiv.org/abs/2607.28545) · [10.2](../10_operations/10.2_debugging.md) · In version 3, Table J.4 gives the best rates of identifying all root causes as 25.3% on 316 medium tasks and 10.0% on 280 hard tasks. Across all 884 incident tasks, the proportion where a model named at least one cause but got none right ranged from 7.2% to 40.2% by model (Table J.1, Eq. 2).

93. [Google SRE, Postmortem Culture](https://sre.google/sre-book/postmortem-culture/) · [10.4](../10_operations/10.4_incident_to_defense.md)

94. [GitHub Actions, Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) · [11.2](../11_autonomy/11.2_permissions.md)

95. [GitHub, About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) · [11.2](../11_autonomy/11.2_permissions.md)

96. [OpenAI, Guardrails and human review](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals) · [11.2](../11_autonomy/11.2_permissions.md)

97. [AWS, Ensuring Idempotency in Amazon EC2 API Requests](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html) · [11.2](../11_autonomy/11.2_permissions.md)

98. [Stripe API, Idempotent requests](https://docs.stripe.com/api/idempotent_requests) · [Stripe, Advanced error handling](https://docs.stripe.com/error-low-level) · [11.2](../11_autonomy/11.2_permissions.md)

99. [Anthropic, Best Practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [11.3](../11_autonomy/11.3_unattended.md)

100. [GitHub Docs, Risks and Mitigations for GitHub Copilot Cloud Agent](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations) · [11.3](../11_autonomy/11.3_unattended.md)

101. [GitHub Docs, Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) · [GitHub Changelog, Copilot code review can now approve pull requests](https://blog.github.com/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/) · [11.2](../11_autonomy/11.2_permissions.md), [11.3](../11_autonomy/11.3_unattended.md)

102. [Thoughtworks Technology Radar, Unattended Overnight Agentic Builds](https://www.thoughtworks.com/radar/techniques/unattended-overnight-agentic-builds) · [11.3](../11_autonomy/11.3_unattended.md)

103. [Addy Osmani, Software Factories, Light and Dark](https://addyosmani.com/blog/software-factories/) · [Cusumano, Factory Concepts and Practices in Software Development: An Historical Overview](https://dspace.mit.edu/handle/1721.1/47992) · [11.3](../11_autonomy/11.3_unattended.md)

104. [(When) Should a Software Factory be Lights-off? Benchmarking Code Review Agents on Bug Detection](https://arxiv.org/abs/2610.13668) · [11.3](../11_autonomy/11.3_unattended.md) · Data in 11.3 (version 1): across 1,000 review tasks from 98 open-source repositories, the best agent caught 71.9% of bugs within its top five comments; on 800 tasks from private company repositories, performance fell by up to 25.5%

105. [Linux kernel documentation, AI Coding Assistants](https://docs.kernel.org/process/coding-assistants.html) · [11.4](../11_autonomy/11.4_accountability.md)

106. [Linux kernel documentation, Kernel Guidelines for Tool-Generated Content](https://docs.kernel.org/process/generated-content.html) · [Gentoo, AI policy](https://wiki.gentoo.org/wiki/Project:Council/AI_policy) · [11.4](../11_autonomy/11.4_accountability.md)

107. [GitHub Docs, GitHub Copilot in IDEs (code referencing)](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-in-ides) · [11.4](../11_autonomy/11.4_accountability.md)

108. [OpenSSF, Security-Focused Guide for AI Code Assistant Instructions](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions) · [Veracode, GenAI Code Security Fall 2026](https://www.veracode.com/blog/fall-2026-genai-code-security/) · [11.4](../11_autonomy/11.4_accountability.md)

109. [GOV.UK, Understand users and their needs](https://www.gov.uk/service-manual/service-standard/point-1-understand-user-needs) · [12.2](../12_organization/12.2_team_roles.md)
