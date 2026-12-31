## Chapter Summary

**The more often you release, the more important it is to catch problems early and limit how many users they affect.**

Roll out features in stages. Compare business outcomes across versions for each user group. Decide in advance when to pause and when to roll back.

Contain an incident first. Then use release records, logs, and execution traces to find the smallest example that reproduces the failure. An agent can gather the evidence, but an engineer confirms the cause and the fix.

Before restoring each record, check its values before and after the faulty update and verify its current version. Preserve legitimate edits made since the incident.

Use the postmortem to design a regression test that reproduces the failure, a safeguard that blocks similar mistakes, and an evaluation that tests the agent’s judgment.

May an agent pause a rollout on its own? Who can authorize it to restore production data? The [next chapter](../11_autonomy/README.md) examines how to grant agents authority and who is accountable when things go wrong.

**Questions for Discussion**

1. Enterprise customers account for 10% of requests on each version. Their valid export rate falls by 5 percentage points. All other rates stay the same. How far does the overall rate fall? Would an alert set to trigger at a drop of 2 percentage points catch the problem?
2. Think of a recent production incident. What regression test would reproduce it? What safeguard in the harness could prevent a similar mistake? How would you test whether the agent makes the same mistake in another setting?
