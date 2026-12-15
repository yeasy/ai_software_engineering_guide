## Chapter Summary

**Capture existing behavior first. Then isolate changes behind seams and divide the work between deterministic tools and coding agents.**

Hyrum’s Law explains why legacy systems contain so many implicit contracts. An agent following greenfield practices may remove essential behavior as part of routine cleanup.

Begin with read-only investigation. Add characterization tests for the part of the system about to change so the team can distinguish deliberate fixes from regressions.

For a critical legacy module, introduce a seam without changing behavior. Compare the implementations on production traffic, resolve discrepancies, and use a feature flag to switch over gradually.

For large migrations, use AST transformations and scripts for common patterns. Give agents feedback from builds and tests as they work through exceptions. Check scope independently and limit the pace to review capacity.

Even with clear intent, well-defined boundaries, and tests protecting legacy behavior, agents can overlook written instructions in a long session. The [next chapter](../06_harness/README.md) opens Part III with the design of a reliable agent harness that enforces constraints at runtime.

**Questions for Discussion**

1. Choose a critical legacy module your team is reluctant to change. If you had to fix a bug in it next week, which three undocumented behaviors might downstream systems depend on? What is the smallest set of characterization tests you would need before letting an agent edit the code?
2. Consider your team’s last cross-repository upgrade or API migration. What share could AST transformations or scripts have handled deterministically? What share consisted of exceptions? What risks would an automated check for out-of-scope changes have exposed?
