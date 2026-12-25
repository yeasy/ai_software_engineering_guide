# Chapter 7. Layered Verification and Risk-Based Review

Users of a collaborative document editor kept reporting the same problem. Text they had just written was reverting to the previous draft. The team traced the fault to a 1,200-line pull request. A coding agent had written it in five minutes, along with 30 passing unit tests. The reviewer had already examined two changes of similar size that day and was too tired to read another, so a glance at the API names and test results was enough to approve it.

The incident exposed a limit of line-by-line review. Reviewers cannot read code as fast as agents can produce it. Even a conscientious reviewer will struggle to keep up.

**To have confidence in code generated at this pace, teams need several layers of verification.**

This chapter examines why manual review falls behind and how to distribute verification across four layers. It shows how independent acceptance testing and mutation testing expose misleading results, then turns to contract testing, impact analysis, and regression diagnosis across modules. It concludes with visual and interaction testing and a risk-based approach to human review.
