# Roadmap — three projects that need real work

**Rule:** nothing here counts as done until the code runs, CI is green and the README reports what was actually measured. Prompts below are *briefs for building*, not generators of results. Do not let an AI invent test counts, bug reports or metrics, and do not publish numbers you did not produce.

Suggested order: 1 → 2 → 3 (each reuses the previous one's lessons). Rough effort for a junior with a day job: 1–2 weeks each.

---

## Project 1 — Cypress + Page Object Model framework

**Why:** the only Cypress repo today uses custom commands and a single spec, not POM. This closes the "Cypress framework" gap.

**Target app (public, made for practice):** https://www.saucedemo.com (login, inventory, cart, checkout; has deliberately problematic users such as `locked_out_user` and `problem_user`). Checked reachable on 8 Dec 2026.

**Scope**
- Pages: Login, Inventory, Cart, Checkout (step one, two, complete).
- Specs: login (valid, invalid, locked-out), add/remove from cart, sort, checkout happy path and validation errors, `problem_user` exploratory notes.
- Structure: `cypress/pages/*.js` (POM), `cypress/fixtures/`, `cypress/support/commands.js` (login via session), `cypress.config.js`, env-based `baseUrl`.
- Reporting: mochawesome (HTML + JSON), screenshots/videos on failure.
- CI: GitHub Actions on push/PR, headless, artifacts uploaded, badge in README.
- README sections: objective, scope, strategy, stack, test cases (table), bugs found (only real ones), how to run, results/CI badge, next steps.

**Brief / prompt (use as a mentor, then write and run the code yourself)**
> I am a junior QA building a Cypress Page Object Model framework against https://www.saucedemo.com. Propose the folder structure and the page-object API for Login, Inventory, Cart and Checkout. Do not write the whole suite. For each page list the locators (prefer `data-test` attributes) and the methods. Then list 15 test cases with ID, title, steps, expected result, and priority. Point out risks such as shared state between specs. I will implement and run everything and report real results.

**Done when:** `npx cypress run` passes locally and in CI; ≥ 15 specs; README table matches the real spec count (`grep -c "it("`).

---

## Project 2 — pytest + requests API testing framework

**Why:** your API work is Postman-based. A code-based framework shows Python API automation and CI.

**Target API (public):** https://dummyjson.com (auth, products, carts, users). Checked reachable on 8 Dec 2026. Alternatives: Serverest (https://serverest.dev, Brazilian e-commerce API), Fake Store API.
Why not Restful-Booker: you already have it in Postman, and porting is less informative than a new API. (Optional: port it later and compare.)

**Scope**
- Endpoints: `POST /auth/login`, `GET /products` (pagination, search, limit/skip), `GET /products/{id}` (including 404), `POST /products/add`, `GET /carts/user/{id}`, `GET /auth/me` with and without a token.
- Layers: `api_client.py` (requests.Session wrapper, base URL, timeouts), `schemas/` (jsonschema), `tests/` by resource, `conftest.py` fixtures (token, test data), markers (`smoke`, `regression`, `negative`).
- Reporting: `pytest-html`, JUnit XML. CI: GitHub Actions matrix (Python 3.11/3.12), artifacts.
- Note: DummyJSON simulates writes (POST/PUT/DELETE do not persist). Say that in the README and assert the documented response, not persistence.

**Brief / prompt**
> I am a junior QA building a pytest + requests framework for https://dummyjson.com. Suggest a project layout and a thin API client class. Give me a table of 20 test cases (ID, endpoint, type positive/negative/boundary, input, expected status and body checks). Explain which behaviours are simulated by the API. Do not generate results. I will implement, run, and record real outcomes.

**Done when:** `pytest` runs green in CI with an HTML report artifact; README counts equal `pytest --collect-only -q`.

---

## Project 3 — E-commerce QA portfolio (documents + automation)

**Why:** it answers the analysis's "Test Plans / Test Cases / Bug Reports / Evidence" checklist in one place. Your ant.social workbook already does this for a social network; this repeats the pattern on a standard e-commerce domain.

**Target app (public, made for practice):** https://automationexercise.com (registration, login, products, cart, checkout; also has an API list). Checked reachable on 8 Dec 2026. Respect the site's terms; do not load-test. Alternative: Serverest front end.

**Scope and deliverables (real, executed)**
- `docs/test-strategy.md`, `docs/test-plan.md` (scope, risks, entry/exit criteria, environments).
- `docs/test-cases/` (aim for ~30 cases, each with ID, priority, steps, expected, **actual result and status after you execute it**).
- `docs/traceability-matrix.md` (requirement → test case).
- `bug-reports/` only for defects **you actually observe**, with evidence (screenshots, request/response). If you find 3 real bugs, publish 3. Zero invented bugs.
- `automation/` a smoke suite (reuse Project 1's framework) for login, search, add to cart, checkout validation.
- `evidence/` screenshots and run output.
- Optionally track tests in Jira free tier **only if** you really use it, and then say so.

**Brief / prompt**
> I am a junior QA documenting a manual test effort for https://automationexercise.com. Create empty Markdown templates (test strategy, test plan, test case, bug report, traceability matrix) with the fields a QA lead would expect, and a checklist of 30 areas to cover grouped by module (account, catalog, cart, checkout, contact). Leave results blank. I will execute each case and fill in actual results and bugs myself.

**Done when:** every test case has an executed status and date; each bug report has evidence; the matrix has no empty rows.

---

## Also planned (already in progress)
4. Execute the 99 ant.social manual cases and publish the results; automate its `books` module.
5. Add case studies for any new real findings using [the template](bug-investigations/TEMPLATE.md).
