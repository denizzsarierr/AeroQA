# ApronQA – Passenger Validation Test Cases

Version: 0.1.0
Requirement: FR-003
Business Rules: BR-PV-01–08

## Preconditions

- Application is running.
- A valid flight is selected.

## Default Test Data

- First name: John
- Last name: Smith
- Email: john@example.com
- Date of birth: 2000-05-15


| Test ID | Scenario | Test Data | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-PV-001 | Valid passenger | Default data | Passenger accepted | Passenger validated and seat selection displayed. | PASS |
| TC-PV-002 | Missing required field | Empty first name | Validation error | Browser required-field validation displayed. | PASS |
| TC-PV-003 | First name length | 1, 2, 50, 51 characters | Only 2 and 50 accepted | 1 and 51 rejected; 2 and 50 accepted. | PASS |
| TC-PV-004 | Last name length | 1, 2, 50, 51 characters | Only 2 and 50 accepted | 1 and 51 rejected; 2 and 50 accepted. | PASS |
| TC-PV-005 | Invalid name characters | John123 | Validation error | First name contains invalid characters. | PASS |
| TC-PV-006 | Invalid email | john@ | Validation error | Browser email validation displayed. | PASS |
| TC-PV-007 | Future date of birth | 2030-01-01 | Validation error | Date of birth cannot be in the future. | PASS |
| TC-PV-008 | Passenger age boundaries | 17, 18, 120, 121 years | Only 18 and 120 accepted | 17 and 121 rejected; 18 and 120 accepted. | PASS |

## Execution Summary

- Execution date: 2026-11-28
- Total: 8
- Passed: 8
- Failed: 0
- Pass rate: 100%
- Defects confirmed: 0

## Execution Steps

1. Select a valid flight.
2. Enter the default passenger data.
3. Modify the field specified in the test case.
4. Click Validate Passenger.
5. Record the actual result and status.
