# Chapter 5. Introducing Coding Agents into Legacy Systems

A company had run its ordering and billing system as a monolith for six years. Impressed by how quickly a coding agent refactored a demo project, an engineer asked it to clean up the 2,400-line `OrderBillingProcessor` and fix an occasional discrepancy in discounts. Fifteen minutes later, the agent proposed a clean division of the code into modules. All 20 unit tests passed. Two hours after deployment, the nightly reconciliation job failed on all 1,200 enterprise orders. The agent had removed an undocumented side effect of rounding and “corrected” the unusual spelling of an error code.

A demo on a new project is easy to get right. Most engineering work involves older systems with incomplete documentation, gaps in test coverage, and years of accumulated dependencies.

**The greatest risk in a legacy system is that an agent will mistake an implicit contract for bad code and remove behavior that has kept the system running for years.**

This chapter explains why practices that work on new projects can fail in older systems. It shows how to investigate existing code, capture its behavior in characterization tests, isolate changes, and compare old and new implementations before replacing one with the other. The final section covers how to combine deterministic rules with agents when a migration requires hundreds or thousands of similar changes.
