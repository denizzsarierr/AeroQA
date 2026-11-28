# ApronQA – Test Plan

Version: 0.1.0
Baseline: v0.1.0-baseline

## 1. Objective

Verify the functionality, reliability, data integrity
and usability of the ApronQA airline booking simulator.

## 2. Test Scope

### In Scope

- Flight search
- Passenger validation
- Seat selection and availability
- Baggage and pricing
- Booking and simulated payment
- Online check-in
- Boarding pass generation
- Boarding validation
- Non-functional requirements

### Out of Scope

- Real payment processing
- External airline integrations
- User authentication
- Production-scale load testing

## 3. Testing Types

| Test Type | Method |
|---|---|
| Smoke Testing | Manual |
| Functional Testing | Manual and automated |
| Negative Testing | Manual and automated |
| Boundary Value Analysis | Manual and automated |
| Integration Testing | API and database |
| End-to-End Testing | Playwright |
| Regression Testing | Pytest and Playwright |
| Performance Testing | Local response time measurement |
| Compatibility Testing | Chromium and Firefox |
| Security Testing | Basic input and SQL injection testing |
| Accessibility Testing | Manual inspection |

## 4. Test Environment

| Component | Technology |
|---|---|
| Operating System | CachyOS Linux |
| Backend | Python and Flask |
| Database | SQLite |
| API Testing | Pytest and curl |
| UI Testing | Playwright |
| Browsers | Chromium and Firefox |
| Version Control | Git and GitHub |
| CI/CD | GitHub Actions |
| Reporting | Pytest HTML and Markdown |

### Test Infrastructure

- Isolated SQLite database
- Controlled clock for time-dependent testing
- Reproducible test data

## 5. Entry Criteria

- Application development completed.
- All smoke tests passed.
- Requirements documented.
- Testing baseline established.
- Isolated test environment available.

## 6. Exit Criteria

- All planned test cases executed.
- All critical test cases passed.
- No unresolved critical or high-severity defects.
- All functional requirements covered.
- All in-scope non-functional requirements verified.
- All automated regression tests passed.
- Final test report completed.

## 7. Test Deliverables

- Test plan
- Test strategy
- Risk assessment
- Manual test cases
- Requirements traceability matrix
- Defect reports
- Automated API tests
- Automated UI tests
- Regression test suite
- CI/CD workflow
- Final QA report

## 8. Responsibilities

| Role | Responsibility |
|---|---|
| Developer | Application development and defect resolution |
| QA Engineer | Test design, execution and defect reporting |
| Test Lead | Test planning, risk assessment and final evaluation |

All roles are performed by the project author.

## 9. Test Schedule

| Phase | Estimated Duration |
|---|---|
| Test Planning | 0.5 day |
| Manual Testing | 1 day |
| Defect Management | 0.5 day |
| API Automation | 1 day |
| UI Automation | 1 day |
| Regression and CI/CD | 0.5 day |
| Final Reporting | 0.5 day |
| Total | 5 days |