## References

### Part I · The Shifting Bottleneck

1. [Demirer, Musolff, and Yang, Writing Code vs. Shipping Code, NBER Working Paper 35275, revised September 2026](https://www.nber.org/papers/w35275) · [Preface](../README.md) · Data in the preface: more than 500,000 developers; autonomous agents raised commits by a cumulative 240% and releases by 30%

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

### Part II · Intent and Architecture

15. [Michael Nygard, Documenting Architecture Decisions, 2011](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [3.2](../03_intent/3.2_design_adr.md)

16. [GitHub, Spec Kit](https://github.com/github/spec-kit) · [3.3](../03_intent/3.3_spec_plan.md)

17. [Kiro, Feature Specs](https://kiro.dev/docs/specs/feature-specs/) · [3.3](../03_intent/3.3_spec_plan.md)

18. [Cursor (now Grok Build), Best Practices for Coding with Agents](https://cursor.com/blog/agent-best-practices) · [3.3](../03_intent/3.3_spec_plan.md)

19. [Spec-Driven Development as Prescribed and as Practiced](https://arxiv.org/abs/2608.25202) · [3.4](../03_intent/3.4_changes.md)

20. [Chroma, Context Rot](https://www.trychroma.com/research/context-rot) · [LOCA-bench: Benchmarking Language Agents Under Controllable and Extreme Context Growth](https://arxiv.org/abs/2602.07962) · [4.1](../04_architecture/4.1_context_boundary.md)

21. [AGENTS.md](https://agents.md/) · [4.3](../04_architecture/4.3_repo_knowledge.md)

22. [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/) · [4.3](../04_architecture/4.3_repo_knowledge.md), [6.1](../06_harness/6.1_checks_over_prompts.md), [6.4](../06_harness/6.4_checkpoints_traces.md)

23. [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) · [4.3](../04_architecture/4.3_repo_knowledge.md), [9.4](../09_evals/9.4_experiments.md) · Data in 9.4: inference cost up by more than 20% on average, with no general improvement in success rates

24. [Agent Skills, Specification](https://agentskills.io/specification) · [4.3](../04_architecture/4.3_repo_knowledge.md)

25. [SkillsBench](https://arxiv.org/abs/2602.12670) · [4.3](../04_architecture/4.3_repo_knowledge.md), [9.4](../09_evals/9.4_experiments.md) · Source data: curated skills raised the average pass rate from 33.9% to 50.5% (87 tasks in 8 domains)

26. [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) · [4.3](../04_architecture/4.3_repo_knowledge.md), [9.4](../09_evals/9.4_experiments.md) · Data in 4.3 and 9.4: 92 of 98 skills had no statistically significant effect

27. [Thoughtworks Technology Radar, Agent Skill Cognitive Surrender](https://www.thoughtworks.com/radar/techniques/agent-skill-cognitive-surrender) · [4.3](../04_architecture/4.3_repo_knowledge.md)

28. [Amazon, Correcting the Financial Times report about recent Amazon.com service incidents and AI](https://www.aboutamazon.com/news/company-news/amazon-outage-ai-financial-times-correction) · [4.3](../04_architecture/4.3_repo_knowledge.md)

29. [RFC 4180, Common Format and MIME Type for CSV Files](https://www.rfc-editor.org/rfc/rfc4180.html) · [4.4](../04_architecture/4.4_dependencies_retire.md)

30. [Spotify Engineering, 1,500+ PRs Later: Spotify's Journey with Our Background Coding Agent (Honk, Part 1)](https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1) · [5.4](../05_legacy/5.4_bulk_migration.md) · Data in 5.4: a single upgrade script of more than 20,000 lines

31. [Airbnb Tech, Accelerating Large-Scale Test Migration with LLMs](https://airbnb.tech/infrastructure/accelerating-large-scale-test-migration-with-llms/) · [5.4](../05_legacy/5.4_bulk_migration.md) · Data in 5.4: nearly 3,500 test files; automated completion rose from 75% to 97%; six weeks in total

32. [Spotify Engineering, Background Coding Agents: Supercharging Downstream Consumer Dataset Migrations (Honk, Part 4)](https://engineering.atspotify.com/2026/4/background-coding-agents-dataset-migrations-honk-part-4) · [5.4](../05_legacy/5.4_bulk_migration.md)

33. [How is Google Using AI for Internal Code Migrations?](https://arxiv.org/abs/2501.06972) · [5.4](../05_legacy/5.4_bulk_migration.md) · Data in 5.4: about 87% of AI-generated code committed without changes in the JUnit3 to JUnit4 migration

34. [Spotify Engineering, Background Coding Agents: Predictable Results Through Strong Feedback Loops (Honk, Part 3)](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3) · [InfoQ, Rewriting All of Spotify’s Code Base, All the Time (on removing the model judge)](https://www.infoq.com/presentations/spotify-ai-codebase-migration-agent/) · [5.4](../05_legacy/5.4_bulk_migration.md) · Data in 5.4: about 25% of outputs vetoed by a model judge across thousands of sessions

### Part III · Constraints and Verification

35. [Claude Code, Hooks reference](https://code.claude.com/docs/en/hooks) · [6.1](../06_harness/6.1_checks_over_prompts.md)

36. [GitHub Docs, About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [6.1](../06_harness/6.1_checks_over_prompts.md)

37. [Anthropic, Writing effective tools for AI agents](https://www.anthropic.com/research/writing-tools-for-agents) · [6.2](../06_harness/6.2_tools_loops.md)

38. [MCP, What is the Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro) · [6.2](../06_harness/6.2_tools_loops.md)

39. [Stripe, Minions: Stripe's One-Shot, End-to-End Coding Agents (Part 2)](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2) · [6.2](../06_harness/6.2_tools_loops.md) · Data in 6.2: nearly 500 internal tools; at most two CI rounds

40. [Addy Osmani, Practical Loop Engineering](https://addyosmani.com/blog/practical-loop-engineering/) · [6.2](../06_harness/6.2_tools_loops.md)

41. [Anthropic, Beyond permission prompts: making Claude Code more secure and autonomous](https://www.anthropic.com/research/claude-code-sandboxing) · [Jer Crane, The PocketOS incident](https://x.com/lifeof_jer/status/2048103471019434248) · [Tom's Hardware, Victim of AI agent that deleted company's entire database gets their data back](https://www.tomshardware.com/tech-industry/artificial-intelligence/victim-of-ai-agent-that-deleted-companys-entire-database-gets-their-data-back-cloud-provider-recovers-critical-files-and-broadens-its-48-hour-delayed-delete-policy) · [6.3](../06_harness/6.3_sandbox_injection.md)

42. [Simon Willison, The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) · [6.3](../06_harness/6.3_sandbox_injection.md)

43. [OWASP, Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) · [Agent Data Injection Attacks are Realistic Threats to AI Agents](https://arxiv.org/abs/2607.05120) · [Who Is Prompt-Injecting Coding Agents?](https://arxiv.org/abs/2611.28763) · [6.3](../06_harness/6.3_sandbox_injection.md)

44. [Claude Code, Bash sandboxing overview](https://code.claude.com/docs/en/sandboxing) · [6.3](../06_harness/6.3_sandbox_injection.md)

45. [Git, git-stash Documentation](https://git-scm.com/docs/git-stash) · [6.4](../06_harness/6.4_checkpoints_traces.md)

46. [Claude Code, Checkpointing](https://code.claude.com/docs/en/checkpointing) · [6.4](../06_harness/6.4_checkpoints_traces.md)

47. [Meta, Diff Risk Score: AI-Driven Risk-Aware Software Development](https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/) · [Automating Low-Risk Code Review at Meta](https://arxiv.org/abs/2605.30208) · [7.1](../07_verification/7.1_review_crisis.md)

48. [Addy Osmani, Agentic Code Review](https://addyosmani.com/blog/agentic-code-review/) · [7.1](../07_verification/7.1_review_crisis.md)

49. [PITest, Mutation Testing Basic Concepts](https://pitest.org/quickstart/basic_concepts/) · [7.2](../07_verification/7.2_independent_acceptance.md)

50. [OpenAI, Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) · [SWE-Bench Pro V2: A Cleaner, Harder-to-Game Coding Benchmark](https://arxiv.org/abs/2610.24206) · [7.2](../07_verification/7.2_independent_acceptance.md), [9.1](../09_evals/9.1_benchmarks.md) · Data in 9.1: about 30% of SWE-Bench Pro tasks are broken

51. [Hypothesis, Stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html) · [7.2](../07_verification/7.2_independent_acceptance.md)

52. [Are Coding Agents Generating Over-Mocked Tests?](https://arxiv.org/abs/2602.00409) · [7.2](../07_verification/7.2_independent_acceptance.md) · Source data: 36% of agents’ test commits added mocks, compared with 26% for non-agents

53. [Evaluating Test-Suite Reduction in Real Software Evolution](https://doi.org/10.1145/3213846.3213875) · [7.2](../07_verification/7.2_independent_acceptance.md) · Source data: across 1,478 failed builds in 32 projects, reduced suites missed some of the faults the original suite detected in up to 52.2% of the builds

54. [Pact](https://pact.io/) · [7.3](../07_verification/7.3_contracts_regression.md)

55. [Git, git-bisect Documentation](https://git-scm.com/docs/git-bisect) · [7.3](../07_verification/7.3_contracts_regression.md)

56. [GOV.UK, Button](https://design-system.service.gov.uk/components/button/) · [7.4](../07_verification/7.4_ui_acceptance.md)

57. [W3C, Focus Not Obscured (Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-enhanced.html) · [7.4](../07_verification/7.4_ui_acceptance.md)

58. [Storybook, Visual tests](https://storybook.js.org/docs/writing-tests/visual-testing) · [7.4](../07_verification/7.4_ui_acceptance.md)

59. [Uber, Running a Software Factory Efficiently at Uber Scale](https://www.uber.com/us/en/blog/efficient-software-factory/) · [7.5](../07_verification/7.5_risk_review.md)

60. [DORA, Working in Small Batches](https://dora.dev/capabilities/working-in-small-batches/) · [7.5](../07_verification/7.5_risk_review.md)

61. [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893) · [8.1](../08_multi_agent/8.1_when_single.md) · Data in 8.1: hidden test pass rate up by about 1 to 5 percentage points at up to 3.8 times the cost

62. [CooperBench](https://arxiv.org/abs/2601.13295) · [8.1](../08_multi_agent/8.1_when_single.md) · Data in 8.1: success rates 30% lower on average when agents collaborate

63. [Anthropic, Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/research/building-c-compiler) · [8.1](../08_multi_agent/8.1_when_single.md), [8.2](../08_multi_agent/8.2_task_split.md) · Data in 8.1: 16 agents fixing the same bug and overwriting one another

64. [Cursor, Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents) · [8.1](../08_multi_agent/8.1_when_single.md), [8.2](../08_multi_agent/8.2_task_split.md) · Data in 8.1: 20 agents with the throughput of two or three

65. [Cognition, Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) · [8.1](../08_multi_agent/8.1_when_single.md)

66. [GitHub, Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) · [8.4](../08_multi_agent/8.4_merge_queue.md)

67. [SLSA, Provenance](https://slsa.dev/spec/v1.2/provenance) · [8.4](../08_multi_agent/8.4_merge_queue.md), [11.4](../11_autonomy/11.4_accountability.md)

68. [OpenAI, Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) · [9.1](../09_evals/9.1_benchmarks.md) · Data in 9.1: 500 tasks validated by human annotators

69. [METR, Many SWE-bench-Passing PRs Would Not Be Merged into Main](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/) · [9.1](../09_evals/9.1_benchmarks.md) · Data in 9.1: four maintainers from three repositories reviewed 296 patches; about half would not be merged

70. [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [9.1](../09_evals/9.1_benchmarks.md), [9.2](../09_evals/9.2_dataset.md), [9.3](../09_evals/9.3_grading_diagnosis.md), [9.4](../09_evals/9.4_experiments.md)

71. [SWE-bench, GitHub Repository](https://github.com/SWE-bench/SWE-bench) · [9.2](../09_evals/9.2_dataset.md)

72. [Trustworthiness of Coding Agents](https://arxiv.org/abs/2612.11858) · [9.3](../09_evals/9.3_grading_diagnosis.md)

73. [Anthropic, Measuring AI agent autonomy in practice](https://www.anthropic.com/research/measuring-agent-autonomy) · [9.3](../09_evals/9.3_grading_diagnosis.md), [11.1](../11_autonomy/11.1_ask_or_check.md)

74. [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) · [Judging the Judges](https://arxiv.org/abs/2604.23178) · [9.3](../09_evals/9.3_grading_diagnosis.md)

75. [Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198) · [9.3](../09_evals/9.3_grading_diagnosis.md)

76. [Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations](https://arxiv.org/abs/2411.00640) · [9.4](../09_evals/9.4_experiments.md)

77. [On the Impact of AGENTS.md Files](https://arxiv.org/abs/2601.20404) · [9.4](../09_evals/9.4_experiments.md) · Source data: median runtime down 28.64% and median output tokens down 16.58% (10 repositories, 124 pull requests)

78. [OpenAI, Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) · [9.5](../09_evals/9.5_model_migration.md)

### Part IV · Autonomy and Organization

79. [Google SRE Workbook, Canarying Releases](https://sre.google/workbook/canarying-releases/) · [10.1](../10_operations/10.1_rollout.md)

80. [Google SRE, Postmortem Culture](https://sre.google/sre-book/postmortem-culture/) · [10.4](../10_operations/10.4_incident_to_defense.md)

81. [GitHub Actions, Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) · [11.2](../11_autonomy/11.2_permissions.md)

82. [GitHub, About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) · [11.2](../11_autonomy/11.2_permissions.md)

83. [OpenAI, Guardrails and human review](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals) · [11.2](../11_autonomy/11.2_permissions.md)

84. [AWS, Ensuring Idempotency in Amazon EC2 API Requests](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html) · [11.2](../11_autonomy/11.2_permissions.md)

85. [Stripe API, Idempotent requests](https://docs.stripe.com/api/idempotent_requests) · [Stripe, Advanced error handling](https://docs.stripe.com/error-low-level) · [11.2](../11_autonomy/11.2_permissions.md)

86. [Anthropic, Best Practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [11.3](../11_autonomy/11.3_unattended.md)

87. [GitHub Docs, Risks and Mitigations for GitHub Copilot Cloud Agent](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations) · [11.3](../11_autonomy/11.3_unattended.md)

88. [GitHub Docs, Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) · [GitHub Changelog, Copilot code review can now approve pull requests](https://blog.github.com/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/) · [11.3](../11_autonomy/11.3_unattended.md)

89. [Thoughtworks Technology Radar, Unattended Overnight Agentic Builds](https://www.thoughtworks.com/radar/techniques/unattended-overnight-agentic-builds) · [11.3](../11_autonomy/11.3_unattended.md)

90. [Linux kernel documentation, AI Coding Assistants](https://docs.kernel.org/process/coding-assistants.html) · [11.4](../11_autonomy/11.4_accountability.md)

91. [Linux kernel documentation, Kernel Guidelines for Tool-Generated Content](https://docs.kernel.org/process/generated-content.html) · [Gentoo, AI policy](https://wiki.gentoo.org/wiki/Project:Council/AI_policy) · [11.4](../11_autonomy/11.4_accountability.md)

92. [GitHub Docs, GitHub Copilot in IDEs (code referencing)](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-in-ides) · [11.4](../11_autonomy/11.4_accountability.md)

93. [OpenSSF, Security-Focused Guide for AI Code Assistant Instructions](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions) · [Veracode, GenAI Code Security Fall 2026](https://www.veracode.com/blog/fall-2026-genai-code-security/) · [11.4](../11_autonomy/11.4_accountability.md)

94. [GOV.UK, Understand users and their needs](https://www.gov.uk/service-manual/service-standard/point-1-understand-user-needs) · [12.2](../12_organization/12.2_team_roles.md)
