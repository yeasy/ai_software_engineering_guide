## Chapter Summary

**Coding agents deliver more reliably when the execution environment enforces rules, stopping conditions, and security boundaries. Longer prompts are no substitute.**

An agent may not follow an instruction. Required checks run every time. When mistakes recur, improve the checks and hooks before considering a different model.

Give the agent a small set of tools tailored to its task. Keep their output relevant and set clear stopping conditions to prevent false passes.

Restrict both file and network access and issue short-lived credentials with minimal privileges to limit the damage from mistakes. To defend against injection, isolate the whole agent process, including its tools and hooks. Break one element of the lethal trifecta to stop prompt injection from leaking data, and treat write access that changes state, such as pushing, deleting, or editing CI, as another outlet that needs isolation or approval. Test that these controls work.

Before a large change, make sure the team can rebuild the environment and knows what checkpoints cover. Keep redacted execution traces to diagnose failures and build evaluation cases.

The harness prevents many unauthorized actions and simple mistakes. Human reviewers still struggle to examine every line of the changes agents produce. The [next chapter](../07_verification/README.md) explores how to reorganize verification and code review.

**Questions for Discussion**

1. Which three rules in your team’s prompts or `AGENTS.md` do agents violate most often? Which could you turn into automated checks or fitness tests? Which should remain advisory?
2. Examine the tools and credentials available to your coding agent. Are all three elements of the lethal trifecta present? If the ability to change state also counts, how many does a single session hold? Which would be easiest to remove?
