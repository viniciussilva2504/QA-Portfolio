# BI-04 — Accepting a trade through the API does not take the book out of circulation

| | |
|---|---|
| **Project / build** | [ant.social](https://github.com/viniciussilva2504/social_media_API/blob/7d4fd69) commit `7d4fd69` |
| **Area** | Trades / consistency between web and API |
| **Severity** | Major (business rule differs by channel) |
| **Priority** | P2 |
| **Status** | Reproduced locally (API), 2026-12-08. Web comparison (CT-WEB-042) still to execute |
| **How found** | Static analysis (DEF-004), then reproduced |

## 1. Problem
On the web, accepting a trade sets `book.is_available = False`. The API `accept` action only changes the trade status. The book stays listed and can receive new trade requests.

## 2. Expected vs actual
| Expected (web behaviour, `respond_trade_view`) | Actual (API `accept`) |
|---|---|
| Trade `accepted`, book `is_available=False`, book hidden from the public list, new requests rejected ("no longer available") | Trade `accepted`, book **still available**, still in the public list, a third user can create a new request (201) |

## 3. Hypothesis
The web view and the API viewset duplicate logic and only the web copy sets `is_available`. Disproved if a signal updates the book on trade save.

## 4. Investigation
Compared `books/views.py::respond_trade_view` with `TradeRequestViewSet.accept`. Ran the full flow through the API with three users.

## 5. Reproduction
Same environment as [BI-01](BI-01-ant-social-jwt-documented-not-implemented.md).

```
bruno POST /trade-request/ (book of ana)            -> 201, status pending
bruno POST /trade-request/<id>/accept/              -> 403   (requester cannot accept)
ana   POST /trade-request/<id>/accept/              -> 200, status accepted
book.is_available after accept                      -> True
GET /antisocial/v1/book/ lists the book             -> True
carla POST /trade-request/ for the same book        -> 201   (should be rejected)
```

## 6. Evidence
[def_repro_output.txt](evidence/ant-social/def_repro_output.txt). Not covered: the web flow in the running app, which I read in code but did not execute.

## 7. Root cause
Business rule implemented only in the web view (confirmed by reading both code paths).

## 8. Suggested fix and regression test
Move the rule into a model or service method used by both channels (accept sets status and `is_available=False` in one transaction). Add a cross-channel test: accept via API, then assert the book is hidden and a new request is rejected.

## 9. Conclusion
High confidence. Good example of why the same scenario should be tested in each channel.
