# Chapter 11. Autonomy and Accountability

Several enterprise customers of a SaaS company paid their renewal invoices at 10 a.m. An hour later, each received a payment reminder warning that service was about to be suspended. The team asked a coding agent to investigate and fix the problem. The request raised four questions. What should the agent verify on its own, and when should it ask for guidance? Once it fixes the bug, may it also resend or recall the emails? Could it handle a backlog of alerts unattended overnight? Who is responsible if the change causes financial losses or introduces code under a restrictive open-source license?

**Before letting an agent work independently, define which decisions it can make, what permissions it has, and who is accountable. Enforce those limits through policy and the system itself.**

This chapter explains when an agent should investigate and when it should ask for a decision. It covers how to assign permissions based on reversibility, make recovery idempotent, and set limits on unattended work. It closes with authorship, open-source licensing, and accountability.
