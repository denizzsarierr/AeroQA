# ApronQA – Test Strategy

Version: 0.1.0

## 1. Testing Approach

ApronQA follows a risk-based and requirements-based
testing approach.

Test cases are derived from functional requirements,
business rules, acceptance criteria and identified risks.

## 2. Test Design Techniques

| Technique | Application |
|---|---|
| Equivalence Partitioning | Passenger data, airport codes, baggage |
| Boundary Value Analysis | Passenger age, name length, baggage weight, time windows |
| Decision Table Testing | Booking, payment and check-in eligibility |
| State Transition Testing | Booking, check-in and boarding states |
| Error Guessing | Duplicate requests, invalid tokens and unexpected inputs |
| Exploratory Testing | UI behavior and unexpected user interactions |

## 3. Test Levels

| Level | Focus | Tool |
|---|---|---|
| Unit | Individual business rules | Pytest |
| Integration | API, services and database | Pytest |
| System | Complete application workflows | Playwright and manual testing |
| Acceptance | Requirements and acceptance criteria | Manual testing |

## 4. Manual Testing Strategy

- Execute positive and negative scenarios.
- Verify expected and actual results.
- Prioritize critical and high-risk scenarios.
- Perform exploratory testing.
- Document reproducible defects.
- Collect screenshots and API responses as evidence.

## 5. Automation Strategy

Prioritize automation for:

- Repetitive test scenarios
- Critical business rules
- Boundary value validation
- API response verification
- End-to-end booking and boarding workflows
- Regression testing

Manual testing remains the primary approach for
exploratory testing and usability evaluation.

## 6. Test Data Management

- Use synthetic passenger and flight data.
- Initialize isolated test databases.
- Prevent dependencies between independent tests.
- Use a controlled clock for time-dependent scenarios.
- Never use real passenger or payment information.

## 7. Defect Management

Defects shall include:

- Unique defect ID
- Summary and description
- Environment
- Steps to reproduce
- Expected and actual results
- Severity and priority
- Supporting evidence
- Current status

Defect lifecycle:

New → Confirmed → In Progress → Fixed → Retest → Closed

Failed retests shall reopen the defect.

## 8. Regression Strategy

- Retest resolved defects.
- Verify affected application modules.
- Execute critical automated workflows.
- Run automated regression tests through GitHub Actions.

## 9. Test Metrics

- Total test cases
- Passed, failed and blocked tests
- Test pass rate
- Requirements coverage
- Defect distribution by severity
- Automated test coverage

## 10. Reporting

Test execution results, defects, coverage gaps
and known limitations shall be documented in
the final QA report.
