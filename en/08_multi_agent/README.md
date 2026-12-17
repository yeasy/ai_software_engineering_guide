# Chapter 8. Multi-Agent Collaboration and Parallel Integration

A team building an event management platform needed to add registration and a waitlist. Once an event filled up, new applicants would automatically join the waitlist. When a registrant canceled, a background job would move the first person on the waitlist into the open spot and send a notification.

To meet the deadline, the team lead assigned the work to three coding agents in parallel. One built the registration and waitlist API, another built the registration and waitlist pages, and the third wrote the background worker to promote people from the waitlist. All three submitted their code in 40 minutes. Every local test passed.

Merging the changes and testing them together took the entire afternoon. The front end read the waitlist position from `waitlist_rank`, while the back end returned `queue_position`. Two agents shared a local test database and overwrote each other’s data, causing intermittent failures. Once the team finally merged the changes into the main branch, two other changes developed in parallel caused a caching error in the attendee export endpoint.

**Running several agents in parallel can save coding time, but it adds work to coordinate tasks, isolate environments, and integrate changes.**

This chapter explains when one agent is enough, how to split work into tasks that can pass acceptance tests independently, and how to isolate databases, ports, and other external state. It concludes with merge queues and integration testing for teams that merge changes frequently.
