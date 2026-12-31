## Glossary

Entries follow the order in which the book introduces the concepts. The last column links to the first detailed discussion of each term.

| Term | Definition | See |
| --- | --- | --- |
| coding agent | An AI system that can inspect a codebase, plan and implement changes, use tools, and run checks. This book often shortens the term to *agent*. | [Chapter 1](../01_intro/README.md) |
| cycle time | In this book, the time from the start of work on a change until users can use it, including time spent waiting for review, integration, and release. DORA’s change lead time is narrower: it runs from commit to production deployment. | [1.2](../01_intro/1.2_cycle_time.md) |
| comprehension debt | The gap that grows when a codebase expands faster than the team can understand it. The cost often surfaces during troubleshooting or subsequent changes. | [1.4](../01_intro/1.4_team.md) |
| vibe coding | An exploratory way of building software by prompting a model and judging the results by how the program runs, with little attention to the code or its long-term maintenance. | [2.1](../02_economics/2.1_two_quadrants.md) |
| AI slop | Generated code that passes the immediate tests at the expense of maintainability. Duplication, excessive complexity, and layers of special cases are common signs. | [2.3](../02_economics/2.3_entropy.md) |
| single source of truth | The one place where a team maintains a business rule or authoritative value. All consumers refer to it so that copies cannot drift apart. | [2.4](../02_economics/2.4_abstraction.md) |
| architecture decision record (ADR) | A short account of an architectural decision, its context, status, and consequences, often with the alternatives rejected and the conditions for revisiting it. | [3.2](../03_intent/3.2_design_adr.md) |
| spec-driven development (SDD) | A development method that starts with verifiable behavior and acceptance cases. The specification guides planning, implementation, and testing. | [3.3](../03_intent/3.3_spec_plan.md) |
| business invariant | A business rule that must hold regardless of the implementation or the order of operations. | [3.3](../03_intent/3.3_spec_plan.md) |
| context rot | A decline in a model’s ability to use relevant information as the context grows longer. | [4.1](../04_architecture/4.1_context_boundary.md) |
| deep module | A module that hides substantial complexity and internal state behind a small interface. | [4.1](../04_architecture/4.1_context_boundary.md) |
| AGENTS.md | A repository’s starting point for coding agents. It records conventions and verification commands that the code alone does not reveal. | [4.3](../04_architecture/4.3_repo_knowledge.md) |
| agent skill | A task guide that an agent loads on demand. A skill typically starts with `SKILL.md` and may include scripts and reference material. | [4.3](../04_architecture/4.3_repo_knowledge.md) |
| Hyrum’s Law | Given enough users of an interface, someone will come to depend on every observable behavior, including those the documentation leaves unspecified. | [5.1](../05_legacy/5.1_brownfield.md) |
| characterization test | A test that captures a system’s current observable behavior. It reveals changes but cannot tell you whether the original behavior was correct. | [5.2](../05_legacy/5.2_archaeology.md) |
| strangler fig pattern | A gradual migration in which callers keep using a stable interface while a new implementation takes over one function at a time until the old system can be retired. | [5.3](../05_legacy/5.3_incremental.md) |
| harness engineering | The design of the environment around a coding agent, including tools, automated checks, feedback loops, sandbox permissions, recovery mechanisms, and execution traces. | [Chapter 6](../06_harness/README.md) |
| hook | A routine the runtime invokes at a specific point in a task. To block a tool call, a hook must run before the call. A hook that runs afterward can detect a problem, but the action has already taken place. | [6.1](../06_harness/6.1_checks_over_prompts.md) |
| architectural fitness function | A check or metric that measures how well a system meets an architectural goal. For example, a check can verify that dependencies between modules run in the intended direction. | [6.1](../06_harness/6.1_checks_over_prompts.md) |
| Model Context Protocol (MCP) | An open protocol that gives AI applications a common interface to external data sources and tools. | [6.2](../06_harness/6.2_tools_loops.md) |
| feedback loop | A cycle in which an agent makes a change, runs deterministic checks, and uses the errors to revise its work until the checks pass or a stopping condition applies. | [6.2](../06_harness/6.2_tools_loops.md) |
| prompt injection | An attack in which instructions embedded in external material, such as a web page, code comment, or tool result, divert an agent from its assigned task. | [6.3](../06_harness/6.3_sandbox_injection.md) |
| lethal trifecta | The risk that arises when a single agent can access private data, read untrusted content, and send information outside the system. | [6.3](../06_harness/6.3_sandbox_injection.md) |
| execution trace | A chronological record of a run, including model and configuration versions, file access, tool calls, results, code changes, and the reason the run stopped. Remove sensitive data before logging. | [6.4](../06_harness/6.4_checkpoints_traces.md) |
| test oracle | An independent basis for deciding whether a system’s observable behavior meets its specification. | [7.2](../07_verification/7.2_independent_acceptance.md) |
| mutation testing | A way to assess a test suite by introducing small faults into copies of the code and checking whether the tests detect them. | [7.2](../07_verification/7.2_independent_acceptance.md) |
| property-based testing | A technique in which a framework generates inputs or sequences of operations to find violations of a stated property, then simplifies a failing case to help reproduce it. | [7.2](../07_verification/7.2_independent_acceptance.md) |
| contract testing | Testing the consumer and the provider against the same interface agreement to check that they agree on requests and responses. | [7.3](../07_verification/7.3_contracts_regression.md) |
| visual regression testing | A comparison of a new screenshot with a baseline under the same viewport, fonts, data, and scroll position to detect unintended changes in layout or styling. | [7.4](../07_verification/7.4_ui_acceptance.md) |
| merge queue | A mechanism that lines up proposed changes, combines each one with the latest target branch and the changes ahead of it, and runs integration checks on the result before allowing the merge. | [8.4](../08_multi_agent/8.4_merge_queue.md) |
| holdout set | Evaluation tasks reserved for testing whether improvements generalize. They play no part in tuning prompts, skills, or rules. | [9.2](../09_evals/9.2_dataset.md) |
| LLM-as-a-Judge | A grading method that uses a language model to assess open-ended work against a rubric. Periodic calibration against human judgments helps detect bias. | [9.3](../09_evals/9.3_grading_diagnosis.md) |
| pass@k / pass^k | With *k* attempts per task, `pass@k` is the fraction of tasks solved at least once and `pass^k` the fraction solved every time. For one task, the corresponding probabilities are those of at least one success and of success on all attempts. | [9.4](../09_evals/9.4_experiments.md) |
| ablation study | A controlled comparison that isolates the contribution of an instruction, skill, or tool by removing or adding it while holding everything else fixed. | [9.4](../09_evals/9.4_experiments.md) |
| idempotency | Repeating the same operation has the same intended effect as performing it once. The responses can differ. | [10.3](../10_operations/10.3_recovery.md) |
| unattended agent | An agent that works without live supervision, within predefined permissions, acceptance criteria, and stopping conditions. Actions that require approval must still wait for it. | [11.3](../11_autonomy/11.3_unattended.md) |
| software factory | A shared system in which multiple agents take tasks from a queue, then write and verify code within a harness. Changes merge automatically or go to a person for approval, depending on risk, and production feedback becomes new tasks. In the 1960s, the term meant organizing programmers around standardized processes. | [11.3](../11_autonomy/11.3_unattended.md) |
