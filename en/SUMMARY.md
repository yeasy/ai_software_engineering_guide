# Summary

- [Preface](README.md)

## Part I · The Shifting Bottleneck

- [Chapter 1. Coding Is No Longer the Bottleneck](01_intro/README.md)
  - [1.1 How the Bottleneck Shifts](01_intro/1.1_bottleneck.md)
  - [1.2 Reducing Cycle Time](01_intro/1.2_cycle_time.md)
  - [1.3 The Engineer’s Role](01_intro/1.3_roles.md)
  - [1.4 Understanding AI-Generated Code](01_intro/1.4_team.md)
  - [Chapter Summary](01_intro/summary.md)

- [Chapter 2. The Economics of Nearly Free Code](02_economics/README.md)
  - [2.1 Disposable Software and Long-Lived Systems](02_economics/2.1_two_quadrants.md)
  - [2.2 Which Principles Still Hold?](02_economics/2.2_cost_shift.md)
  - [2.3 How AI Accelerates Software Entropy](02_economics/2.3_entropy.md)
  - [2.4 Local Gains and System-Wide Costs](02_economics/2.4_abstraction.md)
  - [Chapter Summary](02_economics/summary.md)

## Part II · Intent and Architecture

- [Chapter 3. Making Tacit Knowledge Verifiable](03_intent/README.md)
  - [3.1 What Agents Miss in Requirements Written for People](03_intent/3.1_requirements.md)
  - [3.2 Design Documents and Architecture Decision Records](03_intent/3.2_design_adr.md)
  - [3.3 Specifications, Business Invariants, and Plan Reviews](03_intent/3.3_spec_plan.md)
  - [3.4 Changing Requirements and a Single Source of Truth](03_intent/3.4_changes.md)
  - [Chapter Summary](03_intent/summary.md)

- [Chapter 4. Designing Codebases and Systems for Coding Agents](04_architecture/README.md)
  - [4.1 Architectural Boundaries Define the Agent’s Context](04_architecture/4.1_context_boundary.md)
  - [4.2 Rejecting Invalid States at Compile Time](04_architecture/4.2_types_invariants.md)
  - [4.3 Repository Maps, On-Demand Skills, and Session Handoffs](04_architecture/4.3_repo_knowledge.md)
  - [4.4 Managing Dependencies and Retiring Interfaces Safely](04_architecture/4.4_dependencies_retire.md)
  - [Chapter Summary](04_architecture/summary.md)

- [Chapter 5. Introducing Coding Agents into Legacy Systems](05_legacy/README.md)
  - [5.1 Why Greenfield Practices Fail in Legacy Systems](05_legacy/5.1_brownfield.md)
  - [5.2 Investigate Before Editing](05_legacy/5.2_archaeology.md)
  - [5.3 Isolating Changes and Replacing Code Incrementally](05_legacy/5.3_incremental.md)
  - [5.4 Automating Routine Changes and Assigning Exceptions to Agents](05_legacy/5.4_bulk_migration.md)
  - [Chapter Summary](05_legacy/summary.md)

## Part III · Verification and Evolution

- [Chapter 6. Enforcing Constraints in the Agent Harness](06_harness/README.md)
  - [6.1 Making Checks Mandatory](06_harness/6.1_checks_over_prompts.md)
  - [6.2 Designing Tools and Feedback Loops for Agents](06_harness/6.2_tools_loops.md)
  - [6.3 Sandboxes, Credentials, and Defenses Against Prompt Injection](06_harness/6.3_sandbox_injection.md)
  - [6.4 Recovery and Execution Traces](06_harness/6.4_checkpoints_traces.md)
  - [Chapter Summary](06_harness/summary.md)

- [Chapter 7. Rethinking Verification and Code Review](07_verification/README.md)
  - [7.1 Why Line-by-Line Review Falls Behind](07_verification/7.1_review_crisis.md)
  - [7.2 Independent Acceptance Testing and False Confidence](07_verification/7.2_independent_acceptance.md)
  - [7.3 Impact Analysis, Contracts, and Regression Testing](07_verification/7.3_contracts_regression.md)
  - [7.4 End-to-End and UI Acceptance Testing](07_verification/7.4_ui_acceptance.md)
  - [7.5 Risk-Based Code Review](07_verification/7.5_risk_review.md)
  - [Chapter Summary](07_verification/summary.md)

- [Chapter 8. Multi-Agent Collaboration and Parallel Integration](08_multi_agent/README.md)
  - [8.1 When One Agent Is Enough](08_multi_agent/8.1_when_single.md)
  - [8.2 Dividing Work into Independently Testable Tasks](08_multi_agent/8.2_task_split.md)
  - [8.3 Isolation Beyond the Working Directory](08_multi_agent/8.3_isolation.md)
  - [8.4 Merge Queues and Integration Testing](08_multi_agent/8.4_merge_queue.md)
  - [Chapter Summary](08_multi_agent/summary.md)

- [Chapter 9. Evaluating and Selecting Models on Real Tasks](09_evals/README.md)
  - [9.1 What Public Benchmarks Can Tell You](09_evals/9.1_benchmarks.md)
  - [9.2 Building a Small Evaluation Set and Preventing Leakage](09_evals/9.2_dataset.md)
  - [9.3 Scoring Runs and Diagnosing Failures](09_evals/9.3_grading_diagnosis.md)
  - [9.4 Controlled Experiments and Reliability](09_evals/9.4_experiments.md)
  - [9.5 Upgrading Models and Managing Migration Risk](09_evals/9.5_model_migration.md)
  - [Chapter Summary](09_evals/summary.md)

## Part IV · Autonomy and Organization

- [Chapter 10. Releases, Troubleshooting, and Recovery in the AI Era](10_operations/README.md)
  - [10.1 Gradual Rollouts for Frequent AI-Generated Changes](10_operations/10.1_rollout.md)
  - [10.2 Debugging Production Code No One Wrote by Hand](10_operations/10.2_debugging.md)
  - [10.3 Containing and Selectively Reversing Faulty Bulk Updates](10_operations/10.3_recovery.md)
  - [10.4 Preventing Incidents from Recurring](10_operations/10.4_incident_to_defense.md)
  - [Chapter Summary](10_operations/summary.md)

- [Chapter 11. Autonomy and Accountability](11_autonomy/README.md)
  - [11.1 When to Investigate and When to Ask](11_autonomy/11.1_ask_or_check.md)
  - [11.2 Permission Levels, Irreversible Actions, and Idempotent Recovery](11_autonomy/11.2_permissions.md)
  - [11.3 Preparing for Unattended Work](11_autonomy/11.3_unattended.md)
  - [11.4 Attribution, Licensing, and Accountability](11_autonomy/11.4_accountability.md)
  - [Chapter Summary](11_autonomy/summary.md)

- [Chapter 12. Engineering Teams and Professional Judgment in the Age of AI](12_organization/README.md)
  - [12.1 How Engineers and Agents Share the Work of Delivery](12_organization/12.1_end_to_end.md)
  - [12.2 How Team Roles Are Changing](12_organization/12.2_team_roles.md)
  - [12.3 Comprehension Debt and the Development of Senior Engineers](12_organization/12.3_comprehension_pipeline.md)
  - [12.4 The Value of Engineering Judgment](12_organization/12.4_craft.md)
  - [Chapter Summary](12_organization/summary.md)

---

- [Appendices](appendix/README.md)
  - [Companion Projects and Exercises](appendix/practice.md)
  - [Glossary](appendix/glossary.md)
  - [References](appendix/references.md)
