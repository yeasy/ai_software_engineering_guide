## Chapter Summary

**Before changing a legacy system, establish which behaviors must stay the same and which results should change.**

Downstream systems may have depended for years on behavior the API documentation never promised.

Have the agent investigate the affected paths in read-only mode, then capture existing behavior in characterization tests.

When replacing a core module, separate structural changes from changes to business rules, run a shadow comparison, and check every difference. Fix and retest any errors before switching over gradually.

For large migrations, use scripts for repeated patterns and agents for exceptions, and pace submissions to match review capacity.

A team may require characterization tests for every change, yet an agent can still skip them. How can the [execution environment](../06_harness/README.md) enforce that requirement?

**Questions for Discussion**

1. Choose a critical module your team is reluctant to change. If you had to fix a bug in it next week, which three undocumented behaviors might downstream systems depend on? What is the smallest set of characterization tests you would need?
2. Think back to your team’s last API migration. Which call sites could a single rule have handled? Which of the remaining calls required a decision from a business owner?
