## Chapter Summary

**A specification should make the team’s assumptions explicit enough for people or agents working independently to reach the same result.**

Document the scope, exceptions, and basis of each rule. Check the requirements against existing code and have the business owner resolve conflicts before work starts.

The design document explains how modules cooperate. An architecture decision record explains the choice and when to revisit it.

State business invariants in the specification and test every implementation against the same edge cases.

When a rule changes, trace every use and test the same transaction on either side of the change. Keep one authoritative copy of any list that changes over time.

Once the rules are clear, how can an agent change a feature without reading half the repository? The [next chapter](../04_architecture/README.md) starts with module boundaries.

**Questions for Discussion**

1. Suppose the store offers 30 yuan off 200 on both May 31 and June 1. On May 31, a customer puts 150 yuan in regular items and a 100-yuan item from brand B in the cart. The customer places the order on June 1. What must the cart check again before checkout? How much should the customer receive for returning the brand B item?
2. Suppose a common promotion rules engine takes over the exclusion list. Eligibility for brands A and B stays the same. Which entries in Table 3-5 need attention? Is recording the review outcome in ADR-014 still sufficient?
