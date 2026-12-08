# CI/CD

| Repo | Workflow | Triggers / what it does |
|---|---|---|
| [social_media_API](https://github.com/viniciussilva2504/social_media_API/blob/HEAD/.github/workflows/ci.yml) | CI | push + PR on `main` and `production` (default branch: `production`); PostgreSQL 15 service, migrate, `manage.py check`, `manage.py test` (161 tests) |
| [Restful-Booker_API_Postman](https://github.com/viniciussilva2504/Restful-Booker_API_Postman/blob/HEAD/.github/workflows/api-tests.yml) | API tests | push, PR, daily 12:00 UTC, manual; Newman; uploads HTML + JSON reports (14 days) |
| [Urban.Grocers_Postman](https://github.com/viniciussilva2504/Urban.Grocers_Postman/blob/HEAD/.github/workflows/api-tests.yml) | API tests | Validates the collection on every push/PR to the `postman` branch. The Newman live run only executes when a `SERVER_URL` repo variable is set (the original TripleTen host is gone) |
| [teste_Cypress_AgendaDeContatos](https://github.com/viniciussilva2504/teste_Cypress_AgendaDeContatos/blob/HEAD/.github/workflows/cypress.yml) | Cypress E2E | push/PR on `exercicio-cypress` (default branch) and `main`; headless Chrome against the deployed app; report and failure screenshots as artifacts |
