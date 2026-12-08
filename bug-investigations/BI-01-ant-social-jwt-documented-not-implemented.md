# BI-01 — README advertises JWT, but the API only supports Token and session auth

| | |
|---|---|
| **Project / build** | [ant.social](https://github.com/viniciussilva2504/social_media_API/blob/7d4fd69) commit `7d4fd69` |
| **Area** | Authentication / documentation |
| **Severity** | Major for documentation accuracy; no runtime defect |
| **Priority** | P2 |
| **Status** | Reproduced locally (API level), 2026-12-08 |
| **How found** | Static analysis during the PAC test plan (DEF-001), then reproduced |

## 1. Problem
The README lists JWT (access + refresh) as an auth method and documents `POST /auth/jwt/token/` and `POST /auth/jwt/refresh/`. A client that follows the README cannot authenticate that way.

## 2. Expected vs actual
| Expected (README lines 18, 81, 169, 252-253) | Actual |
|---|---|
| JWT via simplejwt: token and refresh endpoints | Both paths return **404**, with or without the `/antisocial/v1/` prefix |
| | Working methods: session (web), DRF Token via `POST /antisocial/v1/login/` (returns `token`, `user_id`, `username`) and `POST /api-token-auth/` (returns `token`) |

## 3. Hypothesis
simplejwt was planned or removed and the README was never updated. If wrong: a JWT route exists under a path I did not try, or the URL conf differs in production.

## 4. Investigation
- Read `social_media/urls.py`: no simplejwt views.
- Read `social_media/settings.py` (REST_FRAMEWORK): authentication classes list session and Token only.
- Posted valid credentials to four JWT-style paths and to the two Token endpoints.

## 5. Reproduction
Environment: commit `7d4fd69`, Python 3.13, Django 6.1.4 from `requirements.txt`, `DEBUG=1`, local test database. User `ana` created with a valid password. Script: [test_def_repro.py](evidence/ant-social/test_def_repro.py).

```
POST /antisocial/v1/auth/jwt/token/   -> 404
POST /antisocial/v1/auth/jwt/refresh/ -> 404
POST /auth/jwt/token/                 -> 404
POST /auth/jwt/refresh/               -> 404
POST /api-token-auth/                 -> 200 keys: ['token']
POST /antisocial/v1/login/            -> 200 keys: ['token', 'user_id', 'username']
```

## 6. Evidence
[def_repro_output.txt](evidence/ant-social/def_repro_output.txt). Not covered: the live Render deployment, which may differ from this commit.

## 7. Root cause
Documentation drift. No JWT code exists in the repository.

## 8. Suggested fix and regression test
Either remove JWT from the README and badge, or implement simplejwt. Add a test that asserts the documented auth endpoints exist (or that the README does not mention routes missing from the URL conf).

## 9. Conclusion
High confidence. Impact: integrators lose time; reviewers who read the README before the code will question the project's accuracy. The manual case is CT-API-009.
