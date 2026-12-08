# Bug investigations

Case studies built from findings I documented myself. Each follows [TEMPLATE.md](TEMPLATE.md).

| ID | Title | Project | Severity | Verification status |
|---|---|---|---|---|
| [BI-01](BI-01-ant-social-jwt-documented-not-implemented.md) | README advertises JWT; code only has Token and session auth | ant.social (DEF-001) | Major (docs) | **Reproduced locally** at API level (8 Dec 2026). Not yet re-run through the manual suite or Swagger UI |
| [BI-02](BI-02-ant-social-feed-not-filtered-by-follows.md) | "Personalized" feed shows every active post | ant.social (DEF-002) | Medium | **Reproduced locally** at API level. Web feed (CT-WEB-012) still to execute |
| [BI-03](BI-03-ant-social-book-owner-cannot-edit-or-delete-via-api.md) | Book owner gets 403 on PATCH/DELETE through the API | ant.social (DEF-003) | Major | **Reproduced locally** at API level. Web delete path not re-tested |
| [BI-04](BI-04-ant-social-accepted-trade-keeps-book-available.md) | Accepting a trade via the API leaves the book available | ant.social (DEF-004) | Major | **Reproduced locally** at API level. Web comparison (CT-WEB-042) still to execute |
| [OpenClaw](https://github.com/viniciussilva2504/OpenClaw_Account_Deletion_QA_Project) | Account deletion does not complete after email confirmation | OpenClaw / ClawBro | Major (proposed) | Evidence is a recording; the README states the limits of that evidence |

"Reproduced locally" means: the ant.social code at commit `7d4fd69` was run on a local test database and the requests below were sent with Django's API client. The script and its output are in [evidence/ant-social/](evidence/ant-social/). It is not the same as executing the manual cases against the running app, which is still planned.
