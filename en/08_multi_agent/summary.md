## Chapter Summary

**Parallel agents save time when clear task boundaries, isolated environments, and reliable integration keep coordination costs under control.**

Compare the time from assignment to acceptance for one agent and several agents. Include the time spent coordinating and reworking changes.

Agree on interfaces first. Tell each agent what it may change, how to verify its work independently, and when to stop.

Worktrees isolate source files. Isolate shared state separately, including databases, queues, caches, and ports.

Test sequences of operations on the merge queue’s candidate commits. Build the final combination once. Verify the provenance and digest before deploying the artifact that passed acceptance tests.

How can a team tell whether switching models or changing a rule improves the quality of its work? The [next chapter](../09_evals/README.md) explains how to evaluate and select models using the team’s own tasks.

**Questions for Discussion**

1. Think of the last feature your team developed in parallel. How long did it take to merge and test the changes together? How would the total time and amount of rework have changed if a single agent had done the work in sequence?
2. If you ran the repository’s integration tests in three separate `git worktree` directories at once, which two shared resources would cause conflicts first? What would be the least expensive way to isolate them?
