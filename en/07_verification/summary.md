## Chapter Summary

**Keeping pace with coding agents requires four layers of verification. Static constraints, automated tests, independent acceptance testing, and risk-based review work together to protect software quality.**

Human reviewers cannot keep up by reading every line. Automate deterministic checks so people can concentrate on intent, architecture, and irreversible risks.

Base independent acceptance testing on the requirements, without sharing implementation details. Use mutation testing and property-based testing to expose false confidence when an agent writes its own tests.

Use shared contract tests to catch inconsistencies between mocks, static impact analysis to set regression coverage, and `git bisect` to locate regressions introduced in a batch of merges.

Have agents check their work in a real browser with fixed viewports, scrolling, and data that exercise edge cases. People remain responsible for approving visual baselines and assessing usability with real users.

Match review effort to the risks in each module. Require evidence with every PR, keep changes small, and scrutinize changes to test assertions that could let an agent pass without fixing the underlying problem.

Once a team can reliably verify one agent’s work, it may try to shorten delivery time by assigning work to several agents in parallel. Even human developers can interfere with each other’s work. What happens when several agents edit the same repository? The [next chapter](../08_multi_agent/README.md) examines multi-agent collaboration and parallel integration.

**Questions for Discussion**

1. Classify your team’s last 10 merged PRs as low, medium, or high risk using Table 7-3. How much time spent reviewing low-risk changes could have gone to high-risk changes?
2. Choose a unit test you trust for a core business rule. Deliberately break a key condition in the code under test, for example by changing `>` to `>=` or removing a permission check. Does the test fail immediately? If it passes, what did it miss?
