## Chapter Summary

**When generating code costs almost nothing, the key decision is where to invest engineering effort for the long term.**

Vibe coding can speed up experiments with disposable prototypes. Never promote a prototype directly to production. Reimplement it under a proper architecture first.

Local implementations and boilerplate are easy to replace. Data models, public interfaces, business invariants, and system boundaries remain expensive to change.

Coding agents tend to copy code and patch local symptoms. Left unchecked, these habits fill the codebase with AI slop and accelerate the growth of software entropy.

Distinguish a shared business rule from a coincidental resemblance. Judge simplicity by how much of the system a rule change affects. Line counts are a poor measure.

The next step is to make the team’s knowledge of business rules and boundaries explicit. An agent cannot infer unspoken agreements or read meeting notes it has no access to. The [next chapter](../03_intent/README.md) shows how to express this tacit knowledge in a form the team can verify.

**Questions for Discussion**

1. Consider an internal tool or feature your team released in the past six months. Was it a disposable experiment or part of a production system that will evolve over time? Did the team invest too much engineering effort or too little?
2. Review an AI-generated pull request you recently merged. Did the agent add a special case in the caller just to pass a test, or copy an existing rule? If that rule changes again, how many places will the team have to update together?
