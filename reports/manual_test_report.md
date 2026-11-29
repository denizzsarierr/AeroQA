# ApronQA – Manual Functional Test Report

Version: 0.1.0
Execution Period: 2026-11-28 – 2026-11-29

## Objective

Verify the functional behavior of ApronQA against
the defined requirements and business rules.

## Test Results

| Module | Total | Passed | Failed | Blocked |
|---|---:|---:|---:|---:|
| Flight Search | 8 | 8 | 0 | 0 |
| Passenger Validation | 8 | 8 | 0 | 0 |
| Seat Selection | 5 | 5 | 0 | 0 |
| Baggage and Pricing | 7 | 7 | 0 | 0 |
| Booking and Payment | 9 | 9 | 0 | 0 |
| Online Check-in | 8 | 8 | 0 | 0 |
| Boarding | 9 | 8 | 0 | 1 |
| Simulation and Health | 6 | 6 | 0 | 0 |
| Total | 60 | 59 | 0 | 1 |

## Test Metrics

- Total planned test cases: 60
- Executed test cases: 59
- Passed: 59
- Failed: 0
- Blocked: 1
- Execution rate: 98.33%
- Pass rate among executed tests: 100%
- Confirmed defects: 0

## Testing Techniques

- Equivalence Partitioning
- Boundary Value Analysis
- Negative Testing
- Decision Table Testing
- State Transition Testing
- API Testing

## Outstanding Verification

- TC-BD-004: Boarding before check-in time.
- HTTP status codes not captured during UI testing.
- Concurrent booking requests.
- Database transaction rollback and integrity.
- Non-functional requirements.

## Conclusion

All executed manual functional tests passed.
No defects were identified during this test cycle.

One test case remains blocked and will be addressed
during automated testing.

Further exploratory, automated and non-functional
testing is required before final release approval.
