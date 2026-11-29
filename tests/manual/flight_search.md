# ApronQA – Flight Search Test Cases

Version: 0.1.0
Module: Flight Search
Requirements: FR-001, FR-002
Environment: Isolated Test Environment

## Preconditions

- Application is running.
- Database contains the default flight data.
- Flight search page is accessible.

## Test Cases


| Test ID | Scenario | Test Data (Origin / Destination)| Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-FS-001 | Valid flight search | WRO / STN | AQ101 and AQ102 displayed | Matching flights displayed correctly. | PASS |
| TC-FS-002 | Missing airport code | WRO / Empty | Search rejected | Browser required-field validation displayed. | PASS |
| TC-FS-003 | Same origin and destination | WRO / WRO | Validation error | Origin and destination must be different. | PASS |
| TC-FS-004 | Invalid airport code | WR / STN | Validation error | Invalid origin airport code. | PASS |
| TC-FS-005 | Lowercase airport codes | wro / stn | Matching flights displayed | Matching flights displayed correctly. | PASS |
| TC-FS-006 | No matching flights | WRO / JFK | No matching flights message | No matching flights found. | PASS |
| TC-FS-007 | Flight information accuracy | WRO / STN | Correct flight information | Flight information displayed accurately. | PASS |
| TC-FS-008 | Departure time sorting | WRO / STN | Correct departure order | Flights displayed in the correct order. | PASS |

## Execution Summary

- Execution date: 2026-11-28
- Total: 8
- Passed: 8
- Failed: 0
- Pass rate: 100%
- Defects observed: 0

## Test Execution Steps

1. Open the flight search page.
2. Enter the specified test data.
3. Click Search Flights.
4. Observe the application response.
5. Compare actual and expected results.
6. Record the test status.

## Expected Flight Information

| Flight | Origin | Destination | Departure (UTC) | Price |
|---|---|---|---|---|
| AQ101 | WRO | STN | 2027-01-15 08:00 | 129 PLN |
| AQ102 | WRO | STN | 2027-01-15 18:30 | 159 PLN |
