# ApronQA – Online Check-in Test Cases

Version: 0.1.0
Requirements: FR-012, FR-013, FR-014
Business Rules: BR-CI-01–08

## Preconditions

- Isolated test environment is running.
- Simulation clock is enabled.
- Two confirmed bookings exist for flight AQ101.

## Test Cases


| Test ID | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-CI-001 | Non-existent booking | Booking rejected | Booking not found. | PASS |
| TC-CI-002 | Check-in before opening | Check-in rejected | Check-in is not open yet. | PASS |
| TC-CI-003 | Check-in at opening boundary | Check-in accepted | Check-in completed successfully. | PASS |
| TC-CI-004 | Check-in at closing boundary | Check-in rejected | Check-in is closed. | PASS |
| TC-CI-005 | Check-in before closing boundary | Check-in accepted | Check-in completed successfully. | PASS |
| TC-CI-006 | Duplicate check-in | Duplicate rejected | Booking is already checked in. | PASS |
| TC-CI-007 | Boarding token uniqueness | Different tokens generated | Both bookings received different tokens. | PASS |
| TC-CI-008 | Boarding pass retrieval | Correct boarding pass returned | HTTP 200: Correct passenger, flight, seat, token and check-in status returned. | PASS |

## Execution Summary

- Execution date: 2026-11-29
- Total: 8
- Passed: 8
- Failed: 0
- Pass rate: 100%
- Defects observed: 0

## Limitations

HTTP status codes for rejected check-in requests
will be verified during API testing.
