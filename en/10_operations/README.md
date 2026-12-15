# Chapter 10. Releases, Troubleshooting, and Recovery in the AI Era

One afternoon, an engineering team used coding agents to merge 18 pull requests. Every automated check passed. Twenty minutes after the release reached all users, enterprise customers began reporting missing line items in billing exports. Some accounts had also been downgraded unexpectedly. The engineer on call checked the change history. Across all 18 changes, no one on the team had written a single line by hand.

Release and troubleshooting practices once assumed that the author was nearby and knew what the change could affect. That assumption breaks down when agents sharply increase the rate of commits.

**When agents generate code rapidly and modify data directly, teams can no longer rely on the author’s knowledge to release, troubleshoot, or recover a system.**

This chapter examines gradual rollouts and the business metrics that matter when AI accelerates delivery. It then explains how to trace a production failure to its cause when no one wrote the code by hand, how to contain and selectively undo faulty bulk updates, and how to prevent incidents from recurring.
