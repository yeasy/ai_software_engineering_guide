# Chapter 4. Encoding Constraints in the Codebase

A multitenant SaaS provider needed to add a tax ID column (`tax_id`) to its monthly invoice CSV. The invoice details already included the tax ID, and anyone authorized to export invoices could see it. The specification called for one extra column.

A coding agent followed calls through 18 files and searched three months of export logs in the test environment. Its patch used an obsolete field name and changed the permission checks. A reviewer spent an afternoon figuring out why one extra column had touched so much code.

**The specification tells the agent what to change. The structure of the codebase determines how much code it has to understand first.**

This chapter uses the invoice export to show how to draw module boundaries, have the compiler check business rules, and document conventions the code cannot express. It closes with two decisions that require tracing the effects of a change beyond the codebase. Who will be affected when the team adds a dependency or retires an interface?
