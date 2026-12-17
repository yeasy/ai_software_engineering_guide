## Chapter Summary

**Engineers once had to remember many of the rules an agent needs. Make those rules explicit through module boundaries, types, and verifiable documentation in the repository.**

Longer inputs can degrade model performance. Deep modules organized by domain and one-way dependencies reduce the amount of code an agent must read for each change.

Express valid state transitions, units of currency, and input checks in static types and schemas. They enforce rules more reliably than comments and stay in sync with the implementation.

Limit `AGENTS.md` to conventions and an index. Put occasional, complex procedures in reviewed skills that load on demand. Keep handoff notes current and remove obsolete entries.

Test dependencies on edge cases, measure peak memory use, and isolate each library behind an adapter. Retire a public interface only after observing zero traffic over a full business cycle.

These practices are straightforward to adopt in a new project. Applying them directly to a five-year-old system with little documentation, few tests, and hidden dependencies can break working software. The [next chapter](../05_legacy/README.md) explains how to introduce agents safely into legacy systems.

**Questions for Discussion**

1. Choose a core feature your team recently changed. How many files did you open and how many directories did you visit to change one rule? If you reorganized the code around one-way dependencies, which two layers would you decouple first?
2. Check the repository’s `AGENTS.md`, the team wiki, or the skills directory. Which rules have gone more than three months without review? Which written reminders could you replace with type definitions or schema validation?
