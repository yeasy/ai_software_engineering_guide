## Chapter Summary

**Grant agents more autonomy in stages, within limits that let the team verify results, reverse changes, and identify who is accountable.**

Agents should verify facts within their permissions and present clear options when people must decide what to promise customers or how much risk to accept.

Classify permissions into four levels by reversibility and external side effects. For irreversible actions, limit execution to approved targets that still qualify, cap retries and spending, and use idempotency keys or the provider’s records to resume safely after an interruption.

Before enabling unattended overnight work, define completion criteria, provide independent checks, isolate the job in a sandbox, and enforce stopping conditions. The person who starts the task cannot approve and merge the result alone.

Attribution, license review, and responsibility for incidents cannot be handed to a tool. The engineers who submit and approve the code are accountable for it, and the organization that ships the software answers for it.

When every team can use similar agents, how will teams divide the work, how will engineers develop their skills, and what will only engineers be able to contribute? The [final chapter](../12_organization/README.md) first follows one change from requirements to release, then returns to the question that opened this book.

**Questions for Discussion**

1. List every tool available to your team’s agents. Which actions cannot be undone with `git revert`? Does each require independent approval, a fresh eligibility check at execution time, and an idempotency key?
2. Before piloting an unattended overnight task, assess the five prerequisites in this chapter. Which is your team’s weakest, and what needs to change first?
