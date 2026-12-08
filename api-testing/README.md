# API testing

| Project | Approach | Highlight |
|---|---|---|
| [Restful-Booker_API_Postman](https://github.com/viniciussilva2504/Restful-Booker_API_Postman) | Postman + Newman, JSON schema, data-driven run (5 CSV rows), token handling | "Findings" section lists observed server quirks (status codes, response behaviour) |
| [Urban.Grocers_Postman](https://github.com/viniciussilva2504/Urban.Grocers_Postman) | Postman collection, Newman in CI | 4 requests, 11 assertions |
| [Urban_Scooter_Automation](https://github.com/viniciussilva2504/Urban_Scooter_Automation) (`tests/api`) | Python `urllib` tests for courier create/login/delete | 29 tests mapped from API1..API31 |
| [social_media_API](https://github.com/viniciussilva2504/social_media_API) | Django REST API: 39 manual API cases plus automated viewset/serializer tests; Swagger at `/api/docs/` | DEF-001, DEF-003, DEF-004 are API findings |

Planned: a pytest + requests framework (see [ROADMAP](../ROADMAP.md)).
