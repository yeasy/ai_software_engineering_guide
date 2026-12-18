## Chapter Summary

**When the pace of change rises sharply, production operations depend on gradual rollouts, evidence-based troubleshooting, selective recovery, and safeguards that prevent recurrence.**

Release changes in small batches behind feature flags. Track business outcomes by group during canary releases and test rollback in advance.

When no one wrote the code by hand, contain the damage first. Then use version information, logs, and execution traces to reproduce the failure in a minimal test. Patching symptoms can conceal the cause.

After a faulty bulk update, stop further writes from the job. Compare records with a preincident snapshot and classify them. Repair in small batches with version checks to preserve legitimate edits made since the incident.

For each high-risk production incident, add a regression test, a constraint in the harness, and a new evaluation task. These safeguards outlast verbal reminders.

Which decisions require human approval, and who is accountable? The [next chapter](../11_autonomy/README.md) examines how to grant agents autonomy in stages and supervise unattended work.

**Questions for Discussion**

1. Review your team’s last canary release. How many metrics measured only API success rates? How many measured business outcomes? If high-value customers account for just 10% of traffic, would aggregate metrics reveal a regression in time?
2. Choose a recent production incident and propose three actions to prevent a recurrence. Define a regression test, a constraint in the harness, and a new evaluation task. Which would be hardest to implement, and why?
