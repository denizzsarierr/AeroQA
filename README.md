# ApronQA

**Airline Software Quality Assurance Project**

ApronQA is a software testing project designed to demonstrate practical Quality Assurance skills through a simulated airline reservation and passenger operations system.

The project focuses on manual testing, API testing, test documentation, defect management, and the validation of critical airline business rules.

## Application Features

- Flight search and passenger validation
- Seat selection and availability management
- Baggage pricing and payment simulation
- Booking confirmation
- Online check-in and boarding pass generation
- Boarding validation and duplicate boarding prevention

## QA Methodologies

- Manual Software Testing
- Functional Testing
- REST API Testing
- Smoke Testing
- Exploratory Testing
- Negative Testing
- Boundary Value Analysis
- Equivalence Partitioning
- Risk-Based Testing
- State Transition Testing
- Defect Reporting
- Retesting and Regression Testing

## Test Results

| Test Category | Total | Passed | Failed | Blocked |
|---|---:|---:|---:|---:|
| Smoke Testing | 13 | 13 | 0 | 0 |
| Manual Functional Testing | 60 | 59 | 0 | 1 |
| Exploratory Testing | 5 | 4 | 1 | 0 |
| Retest & Regression HTTP Checks | 5 | 5 | 0 | 0 |

The exploratory testing failure resulted in a documented defect that was subsequently fixed and retested successfully.

## Defect Management

| Defect ID | Description | Severity | Status |
|---|---|---|---|
| BUG-001 | Oversized flight ID causes HTTP 500 | Medium | Closed |

The defect management process included:

- Defect identification and reproduction
- Defect reporting
- Root cause analysis
- Defect resolution
- Retesting and targeted regression testing

[View Defect Report](docs/bug_reports/BUG-001.md)

## QA Documentation

| Document | Description |
|---|---|
| [Functional Requirements](docs/requirements/functional_requirements.md) | System functionality |
| [Business Rules](docs/requirements/business_rules.md) | Airline business logic |
| [Non-Functional Requirements](docs/requirements/non_functional_requirements.md) | Quality requirements |
| [Traceability Matrix](docs/requirements/traceability_matrix.md) | Requirement and test coverage |
| [Test Plan](docs/test_plans/test_plan.md) | Testing scope and objectives |
| [Test Strategy](docs/test_plans/test_strategy.md) | Testing methodologies |
| [Risk Assessment](docs/test_plans/risk_assessment.md) | Risk identification and prioritization |
| [Manual Test Cases](tests/manual/) | Test scenarios and execution results |
| [Smoke Test Report](reports/smoke_test_report.md) | Initial system verification |
| [Manual Test Report](reports/manual_test_report.md) | Functional testing results |

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| API Testing | cURL |
| Version Control | Git, GitHub |
| Environment | Linux |

## Running the Application

Install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start the isolated testing environment:

```bash
python run_smoke.py
```

Open:

http://127.0.0.1:5001

The testing environment provides a fresh database,
predefined test data, and a controlled simulation clock
for time-dependent airline operations.

## Project Structure

```text
ApronQA/
├── app/
├── docs/
│   ├── requirements/
│   ├── test_plans/
│   └── bug_reports/
├── tests/
│   ├── manual/
│   ├── api/
│   ├── ui/
│   └── regression/
├── reports/
├── run.py
├── run_simulation.py
├── run_smoke.py
├── requirements.txt
└── README.md
```

## Project Status

Version: 0.1.0 — In Development

Completed:

- Airline application development
- Requirements documentation
- Test planning and risk assessment
- Smoke testing
- Manual functional testing cycle
- Initial exploratory testing
- Defect reporting and resolution
- Targeted regression testing

Planned:

- Automated API testing with Pytest
- Automated UI testing with Playwright
- Comprehensive regression testing
- Non-functional testing
- CI integration with GitHub Actions

## Disclaimer

ApronQA is an independent educational project.
It is not affiliated with any airline and does not
process real reservations or payments.
