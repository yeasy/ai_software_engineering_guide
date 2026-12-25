# Chapter 10. Releases, Troubleshooting, and Recovery

On a Thursday morning, at the operations team’s request, an engineer had a coding agent write a batch job to archive trial tenants that had long since expired. The script finished in four seconds. Before long, employees at 420 paying companies could no longer log in. All of those companies had started on a trial years earlier, and the filter had not accounted for it.

The team wanted to restore service at once but hesitated. Rolling the whole database back to last night’s backup would erase every order from that morning. A second script from the agent to reverse the changes might overwrite records that support staff had just repaired.

Release and troubleshooting practices once assumed that the author was nearby and knew what a change could affect. That assumption breaks down when agents sharply increase the pace of change.

**When agents generate code rapidly and modify data directly, teams can no longer rely on the author’s knowledge to release, troubleshoot, or recover a system.**

This chapter examines gradual rollouts and the business metrics that matter when AI accelerates delivery. It then explains how to trace a production failure to its cause when no one wrote the code by hand, how to contain and selectively undo faulty bulk updates, and how to prevent incidents from recurring.
