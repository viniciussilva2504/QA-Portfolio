# QA-Portfolio — Vinicius Jesus da Silva

**QA Engineer | Test Automation | API Testing | Cypress | Selenium | Python**
[LinkedIn](https://www.linkedin.com/in/vjsilva2504/) · [Portfolio site](https://portfolio-ebon-nine-95.vercel.app/) · [GitHub profile](https://github.com/viniciussilva2504)

This repository is an **index**. The work itself lives in the repos linked below. Everything listed here exists today; the roadmap at the bottom is clearly marked as not done yet.

## Start here (5-minute path)

1. **A full test plan on a real app:** the [ant.social PAC workbook](https://github.com/viniciussilva2504/social_media_API/blob/HEAD/docs/PAC_Suite_de_Testes_ant_social.xlsx) (99 manual cases, 18 scenarios, 12 documented findings, 161 automated tests mapped).
2. **A bug investigation:** [bug-investigations/](bug-investigations/) (four ant.social case studies, each reproduced locally at API level) and the [OpenClaw account-deletion case study](https://github.com/viniciussilva2504/OpenClaw_Account_Deletion_QA_Project).
3. **API testing in CI:** [Restful-Booker](https://github.com/viniciussilva2504/Restful-Booker_API_Postman) (34 requests, 87 assertions, scheduled GitHub Actions run).
4. **UI automation with POM:** [Urban Routes](https://github.com/viniciussilva2504/Urban_Routes_Automation), [Urban Scooter](https://github.com/viniciussilva2504/Urban_Scooter_Automation).
5. **Cypress E2E in CI:** [Agenda de Contatos](https://github.com/viniciussilva2504/teste_Cypress_AgendaDeContatos).

## Map

| Folder | What is in it | Real work it points to |
|---|---|---|
| [test-plans/](test-plans/) | Strategy, scope, risk analysis | ant.social workbook (sheets *Analise*, *Riscos e defeitos*, *Cenarios*), Urban Scooter workbook, OpenClaw `docs/TEST_PLAN.md` |
| [test-cases/](test-cases/) | Manual and automated case suites | ant.social 99 manual cases, Cypress cases AC-01..AC-10, Urban Scooter cases USBR/API/Android |
| [api-testing/](api-testing/) | Collections, schema checks, quirks found | Restful-Booker, Urban.Grocers, Urban Scooter API, ant.social API (Django test client) |
| [automation/](automation/) | UI and mobile automation | Cypress, Selenium + pytest + POM, Appium (Urban Scooter, ZU), Playwright (OpenClaw) |
| [ci-cd/](ci-cd/) | Pipelines that run the tests | GitHub Actions in ant.social, Restful-Booker, Urban.Grocers (validation), Cypress |
| [bug-investigations/](bug-investigations/) | Write-ups with expected vs actual, evidence, severity | ant.social DEF-001..004, OpenClaw |

## Projects at a glance

| Project | Type | Stack | Evidence | CI |
|---|---|---|---|---|
| [ant.social](https://github.com/viniciussilva2504/social_media_API) | Manual plan + automated tests | Django, DRF, pytest/Django tests, PostgreSQL | 161 tests pass; 99 manual cases; 12 findings | GitHub Actions |
| [Restful-Booker_API_Postman](https://github.com/viniciussilva2504/Restful-Booker_API_Postman) | API | Postman, Newman | 34 requests, 87 assertions, HTML report artifact | GitHub Actions (push, PR, daily) |
| [teste_Cypress_AgendaDeContatos](https://github.com/viniciussilva2504/teste_Cypress_AgendaDeContatos) | E2E | Cypress, `cy.intercept` | 10 tests | GitHub Actions |
| [Urban_Scooter_Automation](https://github.com/viniciussilva2504/Urban_Scooter_Automation) | Web + API + Android | Selenium, pytest, POM, Appium | Workbook-driven; GIFs + JUnit | not configured |
| [Urban_Routes_Automation](https://github.com/viniciussilva2504/Urban_Routes_Automation) | Web E2E | Selenium, pytest, POM | 12 cases, demo GIF | not configured |
| [Urban.Grocers_Postman](https://github.com/viniciussilva2504/Urban.Grocers_Postman) | API | Postman, Newman | 4 requests, 11 assertions | GitHub Actions (collection validation; live run needs a server URL) |
| [OpenClaw_Account_Deletion_QA_Project](https://github.com/viniciussilva2504/OpenClaw_Account_Deletion_QA_Project) | Bug investigation | Playwright (Python/TS) | Report, evidence, harness tests | not configured |
| [ZU_Python_Automation](https://github.com/viniciussilva2504/ZU_Python_Automation) | Mobile | Appium, pytest | 2 tests, screen recording | not configured |

> Honest scope note: the TripleTen-hosted stands behind Urban Scooter and Urban.Grocers returned HTTP 404 when last checked (4 Nov 2026), and Urban Routes needs an environment-specific instance URL. Those suites cannot be re-run from the repo without a live stand. The READMEs say so, and each keeps its recorded evidence (GIFs, videos, reports).

## Bug investigations

See [bug-investigations/README.md](bug-investigations/README.md). Each case follows [the template](bug-investigations/TEMPLATE.md): problem, hypothesis, investigation, reproduction, logs, conclusion.

## Roadmap

Planned, **not done yet**. Each item will only be added to the tables above when real code and real results exist. Briefs are in [ROADMAP.md](ROADMAP.md).

1. Cypress + Page Object Model framework with GitHub Actions and reports.
2. pytest + requests API testing framework with HTML report and CI.
3. E-commerce QA portfolio (test strategy, plan, cases, bug reports, automation, evidence) on a public practice app.
4. Full manual regression of ant.social and automation of its books/trade module.

## Contact

[LinkedIn](https://www.linkedin.com/in/vjsilva2504/)
