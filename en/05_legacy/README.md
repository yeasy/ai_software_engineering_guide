# Chapter 5. Changing Legacy Systems Safely

A company had run its ordering and billing system as a monolith for six years. Impressed by how quickly a coding agent refactored a demo project, an engineer asked it to clean up the core billing class, `OrderBillingProcessor`, and fix an occasional discrepancy in discounts. Fifteen minutes later, the agent proposed a clean division of the code into modules, along with 20 unit tests it had written itself. All of them passed.

The change shipped that day. That night, the reconciliation job failed to balance on all 1,200 multi-currency enterprise orders. Undocumented code in the pricing method wrote an exchange rate rounding cache that the invoice logic in the same class quietly read. The agent had removed that code as an unnecessary side effect.

A demo on a new project is easy to get right. Most engineering work involves older systems with incomplete documentation, gaps in test coverage, and years of accumulated dependencies.

**The greatest risk in a legacy system is that an agent will mistake an implicit contract for bad code and remove behavior that has kept the system running for years.**

This chapter explains why practices that work on new projects can fail in older systems. It shows how to investigate existing code, capture its behavior in characterization tests, isolate changes, and compare old and new implementations before replacing one with the other. The final section covers how to combine deterministic rules with agents when a migration requires hundreds or thousands of similar changes.
