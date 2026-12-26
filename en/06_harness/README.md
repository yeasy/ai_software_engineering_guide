# Chapter 6. Enforcing Constraints in the Agent Harness

A multitenant SaaS product allowed only tenant administrators to export tickets, and only public fields could appear in the export. During an update, a coding agent wrote the entire ticket object to a CSV file. Customers who downloaded it could see internal settlement costs and risk assessment notes.

The team fixed the endpoint and added a warning in bold to `AGENTS.md` and the prompts. “Customer exports must never include internal fields.” Two weeks later, another engineer asked an agent to add an endpoint for monthly summaries. The same fields leaked again.

The new session had loaded the instruction. The agent ignored it, and no check flagged the violation before the change was committed.

**A rule that applies to every export needs a check that covers every export.**

The environment around a coding agent is called a **harness**. It includes automated checks, tools with controlled access, feedback loops, a sandbox, checkpoints, and execution traces. For details on the execution loop and sandbox internals, see [*Harness Engineering Guide*](https://baohua.ai/books/harness_engineering_guide/en/).

This chapter explains why automated checks are more reliable than written instructions, how to design tools and feedback loops for agents, and how to use sandboxes and credentials to limit the damage from prompt injection. It concludes with ways to prepare for recovery before a large change and use execution traces to investigate failures.
