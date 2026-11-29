# ApronQA – Booking and Payment Test Cases

Version: 0.1.0
Requirements: FR-008, FR-009, FR-010, FR-011
Business Rules: BR-BK-01–10

## Preconditions

- Isolated test environment is running.
- Default flight data is available.
- No existing bookings.

## Test Cases


| Test ID | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-BK-001 | Successful payment | Confirmed booking created | Confirmed booking created with a unique ID and a total price of 194 PLN. | PASS |
| TC-BK-002 | Failed payment | Booking rejected; seat remains available | Payment failure warning displayed. Seat availability confirmed by TC-BK-006. | PASS |
| TC-BK-003 | Invalid passenger data | HTTP 400 | HTTP 400: First name contains invalid characters. | PASS |
| TC-BK-004 | Invalid seat | HTTP 404 | HTTP 404: Seat not found. | PASS |
| TC-BK-005 | Invalid baggage weight | HTTP 400 | HTTP 400: Baggage weight must be between 0 and 20 kg. | PASS |
| TC-BK-006 | Manipulated client price | Server calculates correct price | HTTP 201: Booking confirmed with the correct total of 19400 grosz. | PASS |
| TC-BK-007 | Duplicate seat booking | Second booking rejected | HTTP 400: Seat is not available. | PASS |
| TC-BK-008 | Retrieve existing booking | Correct booking details returned | HTTP 200: Correct flight, seat, baggage, price and booking status returned. | PASS |
| TC-BK-009 | Retrieve non-existent booking | HTTP 404 | HTTP 404: Booking not found. | PASS |

## Execution Summary

- Execution date: 2026-11-29
- Total: 9
- Passed: 9
- Failed: 0
- Pass rate: 100%
- Defects observed: 0

## Limitations

Concurrent booking requests and database transaction
rollback will be verified during automated testing.

