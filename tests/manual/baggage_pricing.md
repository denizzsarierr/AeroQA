# ApronQA – Baggage and Pricing Test Cases

Version: 0.1.0
Requirements: FR-006, FR-007
Business Rules: BR-BP-01–08

## Preconditions

- Isolated test environment is running.
- Flight AQ101 is selected.
- Passenger information is valid.
- Seat 1A is available and selected.

## Default Test Data

- Flight price: 129 PLN
- Seat price: 25 PLN
- Currency: PLN

## Test Cases


| Test ID | Scenario | Test Data | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-BP-001 | No baggage | 0 kg | 0 PLN | Baggage fee was 0 PLN. | PASS |
| TC-BP-002 | Standard baggage | 0.01, 5, 10 kg | 40 PLN | All weights correctly priced at 40 PLN. | PASS |
| TC-BP-003 | Heavy baggage | 10.01, 15, 20 kg | 80 PLN | All weights correctly priced at 80 PLN. | PASS |
| TC-BP-004 | Invalid baggage weight | -0.01, 20.01 kg | Validation error | Invalid weights rejected with HTTP 400. | PASS |
| TC-BP-005 | Invalid data types | String, null, boolean | HTTP 400 | All three invalid data types returned HTTP 400. | PASS |
| TC-BP-006 | Total price calculation | 0, 10, 20 kg | 154, 194, 234 PLN | All total prices calculated correctly. | PASS |
| TC-BP-007 | Standard seat pricing | 3A, 10 kg | 179 PLN | Total price was 179 PLN. | PASS |

## Execution Steps

1. Select flight AQ101.
2. Validate passenger information.
3. Select the required seat.
4. Enter the specified baggage weight.
5. Calculate the total price.
6. Compare actual and expected results.
7. Record the test status.

## Execution Summary

- Execution date: 2026-11-28
- Total: 7
- Passed: 7
- Failed: 0
- Pass rate: 100%
- Defects observed: 0
