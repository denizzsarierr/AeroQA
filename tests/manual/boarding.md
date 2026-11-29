# ApronQA – Boarding Test Cases

Version: 0.1.0
Requirements: FR-015, FR-016, FR-017
Business Rules: BR-BD-01–10

## Preconditions

- Isolated test environment is running.
- Simulation clock is enabled.
- Two confirmed and checked-in bookings exist.
- Valid boarding tokens are available.

## Test Cases

| Test ID | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-BD-001 | Invalid boarding token | HTTP 404 | HTTP 404: Invalid boarding token. | PASS |
| TC-BD-002 | Empty boarding token | HTTP 400 | HTTP 400: Boarding token is required. | PASS |
| TC-BD-003 | Wrong flight | Boarding rejected | HTTP 400: Boarding pass belongs to another flight. | PASS |
| TC-BD-004 | Boarding before check-in time | Boarding rejected | Requires controlled test data. Deferred to automation. | BLOCKED |
| TC-BD-005 | Boarding before opening | Boarding rejected | Boarding is not open yet. | PASS |
| TC-BD-006 | Boarding at opening boundary | Boarding accepted | Passenger boarded successfully at 07:15:00. | PASS |
| TC-BD-007 | Boarding closing boundaries | Closing time rejected; one second before accepted | 07:45:00 rejected; 07:44:59 accepted. | PASS |
| TC-BD-008 | Duplicate boarding | Duplicate rejected | Passenger has already boarded. | PASS |
| TC-BD-009 | Boarding status update | Status and timestamp recorded | HTTP 200: Status boarded and correct timestamp returned. | PASS |

## Execution Summary

- Execution date: 2026-11-29
- Total: 9
- Passed: 8
- Failed: 0
- Blocked: 1
- Pass rate (excluding blocked): 100%
- Defects observed: 0

## Limitations

TC-BD-004 requires controlled test data and will
be verified during automated testing.

The HTTP status code for duplicate boarding
will also be verified during API testing.
