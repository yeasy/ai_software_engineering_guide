## Chapter Summary

**An agent is more likely to deliver what the business intends when the team turns tacit agreements into a single, verifiable source of truth in the repository. Clever prompting cannot supply that knowledge.**

Document the scope, exclusions, and basis for each rule. Before coding, have the agent compare the requirements with the code and refer conflicts to the business owner.

Use the design document to establish who owns the data. Record rejected alternatives and conditions for reconsideration in an ADR so that agents do not repeat past mistakes.

Executable specifications, business invariants, and shared cases keep independent implementations consistent. Review the plan before complex changes and keep documentation light for small fixes.

Turn each change into a clear statement of scope. Have the agent list every place the rule applies, regardless of wording, and review the list before it edits anything. Add a failing test before changing the implementation, and finish high-risk changes with a blind check in a fresh session. Keep a single copy of volatile lists and configuration, and update current documents and test cases whenever the rule changes.

Even clear requirements cannot prevent a small feature from exhausting an agent’s context window if the agent has to read half the repository. The [next chapter](../04_architecture/README.md) examines how to design codebases and system architectures for coding agents.

**Questions for Discussion**

1. Choose a feature your team recently released. Identify two business exceptions everyone knew but no one documented. Where would a new hire or coding agent go wrong with only the repository and requirements to work from?
2. Review the team’s requirements, design documents, and help pages. In how many places does a core rule appear, such as an access threshold, discount allocation policy, or billing cycle? Which of them use different wording that a keyword search would miss? If the rule changed next week, which places should read from a shared source, and which would need to be updated alongside it?
