# ApronQA – Seat Selection Test Cases

Version: 0.1.0
Requirements: FR-004, FR-005
Business Rules: BR-SS-01–07

## Preconditions

- Isolated test environment is running.
- Default flight data is available.
- Passenger information is valid.

## Test Cases

| Test ID | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-SS-001 | Display seat map | 60 seats displayed for AQ101 | All 60 seats displayed correctly. | PASS |
| TC-SS-002 | Booked seat availability | Confirmed seat becomes unavailable | Seat 1A became unavailable after booking. | PASS |
| TC-SS-003 | Select unavailable seat | Selection rejected | Unavailable seat could not be selected. | PASS |
| TC-SS-004 | Select seat from another flight | HTTP 400 | Seat does not belong to the selected flight. | PASS |
| TC-SS-005 | Select non-existent seat | HTTP 404 | Seat not found. | PASS |

## Execution Summary

- Execution date: 2026-11-28
- Total: 5
- Passed: 5
- Failed: 0
- Pass rate: 100%
- Defects observed: 0