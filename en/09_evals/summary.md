## Chapter Summary

**Judge models, rules, and agent workflows by how consistently they complete the team’s own tasks, follow its rules, and minimize rework.**

Public leaderboards help narrow the field. Differences in technology stacks and merge criteria, along with data contamination, make testing in the team’s private repository essential.

Start with 20 to 40 tasks drawn from past incidents and rework. Keep snapshots from before the fixes, include tasks that leave critical rules unstated, and reserve some tasks for model selection.

Give independent hidden tests the most weight, and disqualify any run that exceeds its permissions. Recalibrate model judges regularly. Use execution traces to diagnose failures.

Change one factor at a time. Compare gains and losses task by task and track time and cost. Use `pass@k` when someone can select a correct result. For unattended work, also check `pass^k`.

Before upgrading, record the old model’s performance, review its special instructions, and include rework in the total cost. Roll out the change in stages.

Once a change passes acceptance tests, how can the team get it to users safely? The [next chapter](../10_operations/README.md) covers progressive rollouts, production debugging, and recovery from operational errors.

**Questions for Discussion**

1. Choose 20 tasks from the last three months of rework and incidents for an initial evaluation set. How would you distribute them across categories? Which two would best test compliance with critical rules left unstated?
2. Suppose independent attempts at the same task have a 70% chance of success each. If that rises to 90%, by how many percentage points does the probability of at least one success in three attempts increase? What about three successes in three? Consider one of your team’s agent workflows. Which matters more, `pass@k` or `pass^k`?
