## Chapter Summary

**Writing code has become cheaper. The cost of a poor decision still matters.**

Even a one-time script can damage production data. Weigh the consequences of failure as well as the expected lifespan of the software.

A self-contained module may be easy to rewrite. Stored data, public interfaces, and system boundaries are harder to change.

An agent that adds a local exception can leave two implementations of a rule for the next developer to check.

Share code when a change in the underlying rule requires both implementations to change together.

Even with a single source of truth, how will an agent know which exceptions apply? The [next chapter](../03_intent/README.md) starts with a storewide promotion.

**Questions for Discussion**

1. A temporary page used to display recommendations. Now evaluators can publish selected products directly to the store’s home page. The tool will still be used for just one day. What additional checks would you run before release, and why?
2. The monthly finance report and the support team’s search results both sort orders by the time they were placed. Support now wants to sort by the most recent customer contact. What code can the teams still share? Which rules should they maintain separately?
