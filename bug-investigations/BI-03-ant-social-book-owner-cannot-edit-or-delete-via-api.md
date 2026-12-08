# BI-03 — Book owner gets 403 when editing or deleting their own book through the API

| | |
|---|---|
| **Project / build** | [ant.social](https://github.com/viniciussilva2504/social_media_API/blob/7d4fd69) commit `7d4fd69` |
| **Area** | Authorization / books API |
| **Severity** | Major (feature unusable through the API) |
| **Priority** | P2 |
| **Status** | Reproduced locally (API), 2026-12-08 |
| **How found** | Static analysis (DEF-003), then reproduced |

## 1. Problem
`PATCH` and `DELETE` on `/antisocial/v1/book/<id>/` are rejected even for the user who created the book. The web UI deletes the same book correctly.

## 2. Expected vs actual
| Expected | Actual |
|---|---|
| Owner (ana): 200 on PATCH, 204 on DELETE | **403** on both |
| Another user (bruno): 403 | 403 (correct, but for the wrong reason) |

## 3. Hypothesis
`IsOwnerOrReadOnly` reads `obj.author`, then `obj.user`. `Book` stores its owner in `owner`, so both lookups return `None` and `None == request.user` is false for everyone.

## 4. Investigation
- `social_media/permissions.py`: `getattr(obj, "author", None)`, fallback `getattr(obj, "user", None)`.
- `books/models/book.py`: field is `owner`; the author's name is in `book_author`.
- `BookViewSet` uses this permission class.
- Sent PATCH and DELETE as owner and as another user.

## 5. Reproduction
Same environment as [BI-01](BI-01-ant-social-jwt-documented-not-implemented.md). Book "Dom Casmurro" created for `ana`.

```
PATCH  as owner ana       -> 403
DELETE as owner ana       -> 403
PATCH  as intruder bruno  -> 403
DELETE as intruder bruno  -> 403
book still exists: True, title unchanged
```

## 6. Evidence
[def_repro_output.txt](evidence/ant-social/def_repro_output.txt). The same permission class works for posts (they use `author`), which explains why post tests pass and nothing caught this: the `books` module has no automated tests (DEF-009).

## 7. Root cause
Field-name mismatch in a shared permission class. Confirmed by code reading and by the responses above.

## 8. Suggested fix and regression test
Make the owner field configurable per viewset (`owner_field = "owner"`) or add `owner` to the lookup. Add API tests for owner, other user and anonymous on PATCH/DELETE.

## 9. Conclusion
High confidence. Security impact is limited (nobody can modify others' books), but the owner cannot manage their own books through the API. It is also the clearest example in this project of a gap between module-level coverage and shared code.
