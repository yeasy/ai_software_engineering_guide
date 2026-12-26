# Chapter 3. Making Tacit Knowledge Verifiable

An online store planned a storewide promotion offering 30 yuan off purchases of 200 yuan or more. The product manager wrote the requirements, and an engineer handed them to a coding agent. In the checkout code, the agent found a list of brands excluded from such discounts. The requirements said nothing about the list. Taking “storewide” literally, the agent deleted it. One line in its change summary mentioned the deletion, and the reviewer missed it.

Everyone who had been with the company for years knew that the supply agreements for brands A and B on the list prohibited storewide discounts. No one thought to mention it. The agent could read the code and the ticket. It had no access to procurement’s contracts or to the informal conversations in which colleagues settled the details.

**Documents written for colleagues assume shared tacit knowledge—context that an agent lacks.**

This chapter explains how to document scope, exceptions, and the reasons for them. It then shows how design documents and architecture decision records preserve the reasoning behind a design, and how specifications, business invariants, and plan reviews resolve ambiguities before coding begins. The final section covers how to maintain a single source of truth as requirements change.
