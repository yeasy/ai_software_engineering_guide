## Chapter Summary

**Judge models, rules, and agent workflows by how consistently they complete the team’s own tasks, follow its rules, and minimize rework.**

Public leaderboards help narrow the field. Differences in technology stacks and merge criteria, along with data contamination, make testing in the team’s private repository essential.

Build an evaluation set of 20 to 40 tasks drawn from past incidents and rework. Use clean snapshots, reserve a holdout set, and leave some critical rules unstated.

Give independent hidden tests the most weight, and disqualify any run that exceeds its permissions. Recalibrate model judges regularly. Use execution traces to diagnose failures.

Change one factor at a time and check each category for regressions. Distinguish `pass@k` from `pass^k` and track time and cost alongside both.

When upgrading models, freeze the baseline, remove obsolete workarounds, and calculate total costs including rework. Roll out the change in stages.

Once agents can work in parallel and the team can verify and evaluate their work, how can it release frequent changes to real users safely, debug them, and recover from mistakes? The [next chapter](../10_operations/README.md) covers progressive rollouts, production debugging, and recovery from operational errors.

**Questions for Discussion**

1. Choose 20 tasks from the last three months of rework and incidents for an initial evaluation set. How would you distribute them across categories? Which two would best test compliance with critical rules left unstated?
2. Consider one of your team’s agent workflows. Which matters more, `pass@k` or `pass^k`? If the success rate per attempt rises from 70% to 90%, how much does the probability of three consecutive successes increase?
