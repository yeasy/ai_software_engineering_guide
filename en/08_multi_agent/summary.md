## Chapter Summary

**Parallel agents save time when clear task boundaries, isolated environments, and reliable integration keep coordination costs under control.**

Multiple agents require coordination and consume extra tokens. Keep a task intact when one agent can finish it in sequence within an acceptable time.

Define contracts before assigning parallel work. Give each subagent exclusive responsibility for its directories and a brief that specifies what it must leave alone, how to run acceptance tests independently, and when to stop.

Worktrees isolate source files. Isolate shared state separately, including databases, queues, caches, and ports.

When merges are frequent, use a merge queue to run stateful integration tests on candidate commits and protect the main branch. Build each artifact once, promote it by digest, and use provenance to confirm that the artifact released is the one that passed those tests.

Once the environment, verification, and parallel integration are reliable, how can a team demonstrate that a new model or rule improves delivery? The [next chapter](../09_evals/README.md) explains how to evaluate and select models using the team’s own tasks.

**Questions for Discussion**

1. Think of the last feature your team developed in parallel. How long did it take to merge and test the changes together? How would the total time and amount of rework have changed if a single agent had done the work in sequence?
2. If you ran the repository’s integration tests in three separate `git worktree` directories at once, which two shared resources would cause conflicts first? What would be the least expensive way to isolate them?
