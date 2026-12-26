## Chapter Summary

**An agent’s autonomy depends on who its actions affect, how much can be undone, and whether the system can block unauthorized actions.**

Let agents verify facts through code, logs, and tests. When a choice affects customer commitments or business risk and policy offers no clear answer, ask a person to decide.

Approve code changes and production actions separately. Before retrying, check that the action is still appropriate and that a retry won’t duplicate it.

Before leaving an agent unattended, define acceptance criteria, isolate the environment, and have the system verify the work independently and enforce stopping conditions. Require review by an engineer other than the person who started the task, except for low-risk changes separately authorized to merge automatically.

The submitter must understand the code. The approver must be able to explain the decision to accept it. The team remains responsible for security and license review.

When agents can help with everything from requirements to release, where should engineers focus their attention? The [final chapter](../12_organization/README.md) follows one feature through delivery and returns to the question that opened this book.

**Questions for Discussion**

1. An approved reminder goes to the email gateway, but no response comes back. The customer has since paid, and the idempotency key is still valid. May you retry with the same key? How would you establish what happened to the first request?
2. Your team plans to let an agent fix failing integration tests overnight. Which of the five prerequisites is weakest on your team? How could you verify during the day that it works?
