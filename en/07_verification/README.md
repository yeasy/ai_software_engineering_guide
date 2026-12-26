# Chapter 7. Layered Verification and Risk-Based Review

Users of a collaborative document editor kept reporting the same problem. Text they had just written was reverting to the previous draft. The team traced the fault to a 1,200-line pull request. A coding agent had written it in five minutes, along with 30 passing unit tests. The reviewer had already examined two changes of similar size that day and was too tired to read another, so a glance at the API names and test results was enough to approve it.

More review time alone might not have helped. As long as each test waited for one save to finish before sending the next, the tests could run indefinitely without losing an edit.

**To verify a change, first identify the conditions under which it could fail.**

This chapter examines why manual review falls behind and how to distribute verification across four layers. It shows how independent acceptance testing and mutation testing expose misleading results, then turns to contract testing, impact analysis, and regression diagnosis across modules. It concludes with visual and interaction testing and a risk-based approach to human review.
