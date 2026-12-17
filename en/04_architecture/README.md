# Chapter 4. Designing Codebases and Systems for Coding Agents

The requirements and specification for a change to a multitenant SaaS application were precise. The team needed to add a tax ID field (`tax_id`) to the monthly invoice export. A coding agent followed references through 18 files covering billing, permissions, caching, and the front end. It also loaded three months of export logs from the test environment. Every unit test passed. In production, the change broke the format of invoice fields sent to enterprise customers via webhooks. It also introduced a 40 MB reporting dependency.

The problem lay in the structure of the codebase. Tangled modules can quickly fill an agent’s context window. Weakly typed interfaces can let invalid states pass unnoticed.

**Module boundaries determine how much code an agent needs to read for a change and how likely it is to break something elsewhere.**

This chapter examines how architectural boundaries limit the context an agent needs and how the compiler can reject invalid states. It then covers repository instructions, skills loaded on demand, and handoff notes between sessions. The final section explains how to assess third-party dependencies and retire old interfaces safely.
