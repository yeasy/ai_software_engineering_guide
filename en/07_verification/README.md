# Chapter 7. Layered Verification and Risk-Based Review

In five minutes, a coding agent submitted a 1,200-line pull request with 30 passing unit tests. After examining two changes of similar size, the reviewer was too tired to read another. A glance at the API names and the passing test results was enough to approve the change. Two hours after release, every bill exported for an existing customer was missing a page.

The incident exposed a limit of a practice teams had relied on for a decade. **Reviewers cannot read code line by line as fast as agents can produce it.** Even a conscientious reviewer will struggle to keep up.

**To have confidence in code generated at this pace, teams need several layers of verification.**

This chapter examines why manual review falls behind and how to distribute verification across four layers. It shows how independent acceptance testing and mutation testing expose misleading results, then turns to impact analysis, contract testing, and regression diagnosis across modules. It concludes with visual and interaction testing and a risk-based approach to human review.
