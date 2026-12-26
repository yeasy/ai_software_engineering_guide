## Chapter Summary

**Engineers and agents reading the same code should be able to tell what a change affects, which conditions must hold, and how to verify them.**

Whether adding a column to an invoice export requires reading the permission and cache code depends on how clearly their interfaces describe what they do to the export.

The compiler can reject a draft invoice, and the parser can reject a fractional cent. Authorization to export a particular invoice still depends on the current request.

Put project conventions in `AGENTS.md` and troubleshooting procedures in skills that load on demand. Leave verified findings and open questions for the next session.

Check a dependency’s origin, test it under realistic load, and confine its use to one module. Retire an endpoint only after clients have migrated, the agreed shutdown date has arrived, and a full business cycle has passed without a request.

What if you inherit a system with years of tangled dependencies and few tests? How can you tell whether a change preserves existing behavior? The [next chapter](../05_legacy/README.md) explains how to introduce agents safely into legacy systems.

**Questions for Discussion**

1. In the system on the right of Figure 4-1, suppose only files exported by finance staff may include tax IDs. Can the agent still limit its reading to the two blue modules? Which assumption has changed?
2. Look through your team’s `AGENTS.md`, wiki, or skills directory for a rule people often break. Could a type, input check, or automated test enforce it? Give an example of a violation and explain where it should be caught.
