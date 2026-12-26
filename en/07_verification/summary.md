## Chapter Summary

**For each change, identify the harm an error could cause and the check that would catch it.**

Static checks and automated tests can enforce explicit rules repeatedly, leaving reviewers time for high-risk decisions that require judgment.

Independent acceptance tests derive expected results from requirements. Mutation testing checks whether the tests catch faults, and property-based testing helps find counterexamples.

Contract tests check that callers and providers agree, impact analysis determines regression coverage, and `git bisect` helps locate the change that introduced a failure.

For a user interface, assess how easily users can complete their main task and check the page’s appearance and behavior in a real browser at different viewport sizes.

Match review effort to risk, submit changes in independently verifiable batches, and include evidence with every PR.

When [several agents](../08_multi_agent/README.md) work in the same repository and each change passes its own tests, what can still go wrong when the changes are combined?

**Questions for Discussion**

1. Classify your team’s last 10 merged PRs as low, medium, or high risk using Table 7-3. How much time spent reviewing low-risk changes could have gone to high-risk changes?
2. Choose a unit test you trust for a core business rule. In an isolated copy, introduce an error in the code under test, for example by changing `>` to `>=`. Does the test fail? If it still passes, which case is missing?
