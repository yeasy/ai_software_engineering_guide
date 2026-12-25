# Chapter 2. The Economics of Nearly Free Code

A startup built an internal operations dashboard in two weeks with a coding agent. The founder estimated that the team had become ten times as productive. Three months later, the team wanted to add role-based permissions and a log of approvals. Each change broke three other parts of the system. The team had to put new features on hold and spend a month untangling the data and permissions and rebuilding the system.

Another team needed a temporary page where internal evaluators could inspect the results of a new recommendation algorithm. The engineers applied the same standards they would have used for a production system. They spent two weeks on design reviews and built three service layers. By the time the page went live, the team had moved on to a different approach.

The first team built a system that would evolve for years as if it were a disposable prototype. The second designed a disposable tool to last a decade.

**As the marginal cost of writing code approaches zero, the economics of engineering decisions change.**

That cost is the labor of writing code. It excludes model usage, review, and verification, which may well cost more than before.

This chapter distinguishes two kinds of software by lifespan and risk. It examines which assumptions no longer hold, which constraints become more valuable, and why AI can accelerate the growth of complexity in a codebase. It closes by weighing the speed of a single change against the cost of maintaining the whole system.
