## Chapter Summary

**Rules that engineers once kept in their heads belong in module boundaries, type definitions, and repository documents, where agents can read and follow them.**

The longer the context, the more easily irrelevant details distract a model. Split modules by business domain and keep dependencies one-way, and an agent reads less code for each change and is less likely to break something elsewhere.

Rules such as invoice states, currency units, and input formats are more reliable as types and schemas than as comments: the compiler reports violations, and the rules stay in sync with the code.

Keep `AGENTS.md` to conventions and an index. Turn occasional, complex procedures into reviewed skills that load only when needed. Keep handoff notes current and delete stale entries.

Before adding a dependency, check where it comes from, then test it under realistic load. Confine any dependency the team adopts to one module behind an adapter. Retire a public interface only after its real traffic has stayed at zero for a full business cycle.

These practices are easy to adopt in a new project. In a five-year-old system with little documentation, few tests, and hidden coupling, applying them directly can break working software. The [next chapter](../05_legacy/README.md) explains how to introduce agents safely into legacy systems.

**Questions for Discussion**

1. Choose a core feature your team recently changed. How many files did you open and how many directories did you visit to change one rule? If you reorganized the code around one-way dependencies, which two layers would you decouple first?
2. Check the repository’s `AGENTS.md`, the team wiki, or the skills directory. Which rules have gone more than three months without review? Which written reminders could you replace with type definitions or schema validation?
