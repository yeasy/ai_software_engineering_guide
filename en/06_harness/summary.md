## Chapter Summary

**Coding agents deliver more reliably when the execution environment enforces rules, stopping conditions, and security boundaries. Longer prompts offer little protection.**

An agent can miss an instruction. Required checks run every time. When mistakes recur, improve the checks and hooks before considering a different model.

Give the agent a small set of tools tailored to its task. Keep their output relevant and set clear stopping conditions to prevent false passes.

Restrict both file and network access, issue short-lived credentials with minimal privileges, and break the lethal trifecta. Test that these controls prevent accidental deletion and limit the damage from prompt injection.

Before a large change, make sure the team can rebuild the environment and knows what checkpoints cover. Keep redacted execution traces to diagnose failures and build evaluation cases.

The harness prevents many unauthorized actions and simple mistakes. Human reviewers still struggle to examine every line of the changes agents produce. The [next chapter](../07_verification/README.md) explores how to reorganize verification and code review.

**Questions for Discussion**

1. Which three rules in your team’s prompts or `AGENTS.md` do agents violate most often? Which could you turn into automated checks or fitness tests? Which should remain advisory?
2. Examine the tools and credentials available to your coding agent. Are all three elements of the lethal trifecta present? Which would be easiest to remove?
