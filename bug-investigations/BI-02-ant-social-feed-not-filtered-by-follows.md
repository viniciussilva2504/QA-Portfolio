# BI-02 — "Personalized" feed shows every active post

| | |
|---|---|
| **Project / build** | [ant.social](https://github.com/viniciussilva2504/social_media_API/blob/7d4fd69) commit `7d4fd69` |
| **Area** | Feed / product behaviour vs documentation |
| **Severity** | Medium |
| **Priority** | P3 |
| **Status** | Reproduced locally (API), 2026-12-08. Web page still to execute |
| **How found** | Static analysis (DEF-002), then reproduced |

## 1. Problem
The README describes a feed made of followed users plus your own posts, and the endpoint table calls it "Personalized feed". Following nobody still returns everyone's posts.

## 2. Expected vs actual
| Expected (README line 94, 276) | Actual |
|---|---|
| Followed users + own posts, newest first | All active posts, newest first |

Context: ant.social is meant to have **no ranking algorithm**. A chronological global feed may be a deliberate product choice. The defect is the mismatch between promise and behaviour, and the product owner should decide which side is right.

## 3. Hypothesis
`FeedViewSet.get_queryset` filters only on `is_active=True`; follow data is never consulted. Disproved if a follow filter lives elsewhere (for example in a mixin).

## 4. Investigation
Read `posts/viewsets/feed_viewset.py` and confirmed no join on `Follow`. Created three users and three posts; `ana` follows nobody.

## 5. Reproduction
Same environment as [BI-01](BI-01-ant-social-jwt-documented-not-implemented.md).

```
ana follows nobody (0 Follow rows)
GET /antisocial/v1/feed/ (Token of ana) -> 200, count 3, authors ['ana', 'bruno', 'carla']
```

## 6. Evidence
[def_repro_output.txt](evidence/ant-social/def_repro_output.txt). Not covered: the HTML `/feed/` page (CT-WEB-012) and the effect of the 60 s response cache.

## 7. Root cause
Query has no follow filter (confirmed by reading the code).

## 8. Suggested fix and regression test
Decide the intended behaviour. If "followed + own": filter on `author__in=following | {user}`. If "global chronological": fix the README and the "personalized" captions. Either way, add a test with a follower and a stranger that asserts which posts appear.

## 9. Conclusion
High confidence on the API. Medium impact because it touches the project's core promise (a feed without algorithmic ranking).
