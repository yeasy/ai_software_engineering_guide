## Chapter Summary

**A reliable harness gives agents feedback on mistakes, limits what they can do, and lets the team recover from faulty changes.**

Make critical rules required checks for merging and verify that the checks actually ran.

Tools should return enough evidence to locate a problem, with clear stopping conditions when no new evidence emerges.

Isolate processes, files, and networks, limit credential privileges, and test the defenses directly.

Save a checkpoint before a large change and record a redacted trace as the agent works so the team can recover and investigate failures.

An agent can misunderstand a requirement even when every check passes. How can [independent acceptance testing and review](../07_verification/README.md) catch that mistake?

**Questions for Discussion**

1. Which rule in your team’s `AGENTS.md` do agents break most often? If you automate the check, how will you know it ran before every merge?
2. An agent investigating an export failure can read customer tickets, query production data, and send email. Which permission could you remove to prevent a leak without hindering the investigation? What shared resources could the agent still change?
