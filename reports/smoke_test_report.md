
# ApronQA – Smoke Test Report

## 1. Test Information

| Field | Details |
|---|---|
| Application | ApronQA |
| Version | 0.1.0 |
| Test Type | Smoke Testing |
| Execution Type | Manual |
| Tester | Deniz Sarier |
| Test Date | 2026-11-28 |
| Environment | Isolated Smoke Test |
| Database | Temporary SQLite Database |
| Simulation Mode | Enabled |
| Overall Result | PASS |

## 2. Objective

The objective of smoke testing is to verify that the
critical application functionalities work correctly
and that the application is stable enough for
further testing.

## 3. Test Environment

- Python 3.14.9
- Flask
- SQLite
- Local test server
- Port: 5001
- Fresh database initialized before execution
- Simulation clock enabled

## 4. Test Execution Results

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| ST-001 | Application startup | Application loads | PASS |
| ST-002 | Health API | HTTP 200 | PASS |
| ST-003 | Flight search | Matching flights displayed | PASS |
| ST-004 | Passenger validation | Valid passenger accepted | PASS |
| ST-005 | Seat selection | Available seat selected | PASS |
| ST-006 | Price calculation | Correct total price | PASS |
| ST-007 | Successful payment | Booking confirmed | PASS |
| ST-008 | Seat availability update | Booked seat unavailable | PASS |
| ST-009 | Simulation Clock | Simulated time updated | PASS |
| ST-010 | Online check-in | Check-in completed | PASS |
| ST-011 | Boarding pass | Correct boarding pass displayed | PASS |
| ST-012 | Boarding validation | Passenger boarded | PASS |
| ST-013 | Duplicate boarding | Request rejected | PASS |

## 5. Test Summary

| Metric | Result |
|---|---|
| Total Test Cases | 13 |
| Passed | 13 |
| Failed | 0 |
| Blocked | 0 |
| Not Executed | 0 |
| Pass Rate | 100% |

## 6. Defects

No defects were observed during this smoke test execution.

This does not guarantee that the application is
defect-free. Detailed functional, negative, boundary
value, integration and regression testing will be
performed in the following stages.

## 7. Conclusion

All 13 smoke test cases passed successfully.

The application is considered stable enough to
proceed with detailed software testing.

The tested application version is accepted as
the initial testing baseline.
