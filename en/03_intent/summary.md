## Chapter Summary

**An agent is more likely to deliver what the business intends when the team turns tacit agreements into a single, verifiable source of truth in the repository. Clever prompting cannot supply that knowledge.**

Document the scope, exclusions, and basis for each rule. Before coding, have the agent compare the requirements with the code and refer conflicts to the business owner.

Use the design document to establish who owns the data. Record rejected alternatives and conditions for reconsideration in an ADR so that agents can avoid past mistakes.

Executable specifications, business invariants, and shared cases keep independent implementations consistent. Review the plan before complex changes and keep documentation light for small fixes.

Turn each change into a clear statement of scope. Have the agent list every place the rule applies, regardless of wording, and review the list before it edits anything. Maintain each rule in one place, and check high-risk changes blind in a fresh session.

Even clear requirements cannot prevent a small feature from exhausting an agent’s context window if the agent has to read half the repository. The [next chapter](../04_architecture/README.md) examines how to design codebases and system architectures for coding agents.

**Questions for Discussion**

1. Choose a feature your team recently released. Identify two business exceptions everyone knew but no one documented. Where would a new hire or coding agent go wrong with only the repository and requirements to work from?
2. Review the team’s requirements, design documents, and help pages. How many times has someone copied a core rule, such as an access threshold, discount allocation policy, or billing cycle? If it changed next week, how would you establish a single source of truth?
