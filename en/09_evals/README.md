# Chapter 9. Evaluating and Selecting Models on Real Tasks

On release day, a new model scored 8 percentage points higher than its predecessor on a leading public coding benchmark. A team of 12 engineers building a SaaS transaction platform immediately made it the default for all their coding agents.

The team handled simple tickets faster that first week. By Friday’s review, however, the team had seen the model miss tenant isolation checks four times in a row while working on TypeScript authorization logic and database migration scripts. While refactoring several modules, it also removed a field that older clients still needed. Engineers spent more time on rework that week than before.

The benchmark scores could be perfectly valid. The tasks simply did not reflect the team’s internal frameworks, long-standing conventions, or release criteria.

**Use public benchmarks to shortlist candidates. Decide whether a model and its workflow are ready for production by testing them on the team’s own work.**

This chapter explains the limits of public benchmarks and how to build a small, inexpensive evaluation set without leaking the answers. It then covers scoring, failure diagnosis, controlled comparisons, and reliability, and closes with how to migrate to a new model at minimal risk.
