# Chapter 10. Releases, Troubleshooting, and Recovery

On Thursday morning, an engineer asked a coding agent to write a batch job to archive tenants whose trials had long since expired. The job ran in four seconds. Soon, employees at 420 paying companies could no longer sign in.

Those companies had all started on trials. Their records still contained the original trial expiration dates. The job checked the dates without checking which plans the customers were on.

Restoring last night’s backup would erase the morning’s orders. Reversing the entire batch could overwrite corrections that support staff had already made.

**An agent can update a batch of records in seconds. If something goes wrong, the team needs to know exactly which records changed, which to restore, and which to leave alone.**

This chapter covers gradual rollouts, troubleshooting in production, recovery from faulty writes, and ways to prevent a repeat incident.
