## Chapter Summary

**Grant agents more autonomy in stages, within limits that let the team verify results, reverse changes, and identify who is accountable.**

Agents should verify facts within their permissions and present clear options when people must decide what to promise customers or how much risk to accept.

Classify permissions into four levels by reversibility and external side effects. For irreversible actions, limit execution to approved targets that still qualify, enforce hard spending limits, and verify the status of requests using idempotency keys.

Before enabling unattended overnight work, define completion criteria, provide independent checks, isolate the job in a sandbox, and enforce stopping conditions. The person who starts the task cannot approve and merge the result alone.

The submitter and the organization releasing the software are responsible for attribution, open-source license compliance, and production incidents.

When teams use similar agents, how should they divide the work? Which skills will new engineers need most? The [final chapter](../12_organization/README.md) explores these questions through a change from requirements to release.

**Questions for Discussion**

1. List every tool available to your team’s agents. Which actions cannot be undone with `git revert`? Does each require independent approval, a fresh eligibility check at execution time, and an idempotency key?
2. Before piloting an unattended overnight task, assess the five prerequisites in this chapter. Which is your team’s weakest, and what needs to change first?
