# Chapter 6. Enforcing Constraints in the Agent Harness

A team running a multitenant SaaS product added a ticket export feature. Only tenant administrators could download the data, and the export was limited to public fields. In a subsequent update, a coding agent serialized the entire ticket model, exposing internal settlement costs and risk assessment notes to customers.

After reviewing the incident, the team added the rule “Customer exports must never include internal fields” in bold to `AGENTS.md` and the prompts. Two weeks later, another engineer asked an agent to add an endpoint for exporting monthly summaries. The same data leaked again. The new session had loaded the instruction, but the agent did not follow it.

**Agents can overlook reminders in a prompt. To prevent repeat failures, enforce the rules in the execution environment.**

The environment around a coding agent is called a **harness**. It includes automated checks, tools with controlled access, a sandbox that limits permissions, feedback loops, and execution traces. For details on the execution loop and sandbox internals, see [*Harness Engineering Guide*](https://baohua.ai/books/harness_engineering_guide/en/).

This chapter explains why automated checks are more reliable than written instructions, how to design tools and feedback loops for agents, and how to use sandboxes and credentials to limit the damage from prompt injection. It concludes with ways to prepare for recovery before a large change and use execution traces to investigate failures.
