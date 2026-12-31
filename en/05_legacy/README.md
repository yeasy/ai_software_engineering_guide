# Chapter 5. Changing Legacy Systems Safely

A company had run its ordering and billing system as a monolith for six years. An engineer asked a coding agent to split up the core billing class, `OrderBillingProcessor`, and fix an occasional discrepancy in discounts. Fifteen minutes later, the agent had finished the changes. All 20 unit tests it had written passed.

The change shipped that day. That night, the amounts on all 1,200 cross-currency enterprise orders failed to reconcile.

The pricing method rounded the exchange rate to the agreed precision and cached it for the invoicing code to read. The agent had removed what looked like an unnecessary cache write. Its tests checked the pricing result but never checked the amount on the invoice.

**The easiest behavior to overlook in a legacy system is one that downstream code depends on but the documentation never mentions.**

This chapter explains why practices that work on new projects can fail in older systems. It shows how to investigate existing code, capture its behavior in characterization tests, isolate changes, and compare old and new implementations before replacing one with the other. The final section covers how to combine deterministic rules with agents when a migration requires hundreds or thousands of similar changes.
