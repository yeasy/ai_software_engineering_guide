# Chapter 4. Encoding Constraints in the Codebase

A team working on a multitenant SaaS application needed to add a tax ID field (`tax_id`) to the monthly invoice export. The requirements and specification were precise. A coding agent followed references through 18 files covering billing, permissions, caching, and the front end. It also ran broad searches through three months of export logs in the test environment, pulling thousands of lines into its context. The change it submitted copied a field name the team had since retired and altered the permission checks along the way. The reviewer spent an afternoon working out why one new field had touched so much code.

The problem lay in the structure of the codebase. Tangled modules can quickly fill an agent’s context window. Weakly typed interfaces can let invalid states pass unnoticed.

**Module boundaries determine how much code an agent needs to read for a change and how likely it is to break something elsewhere.**

This chapter examines how architectural boundaries limit the context an agent needs and how the compiler can reject invalid states. It then covers `AGENTS.md`, skills, and handoff notes between sessions. The final section explains how to assess third-party dependencies and retire old interfaces safely.
