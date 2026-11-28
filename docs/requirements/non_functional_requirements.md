# ApronQA – Non-Functional Requirements

Version: 0.1.0

| ID | Category | Requirement |
|---|---|---|
| NFR-001 | Performance | API responses shall complete within 500 ms under normal local test conditions. |
| NFR-002 | Performance | The main page shall load within 2 seconds in the local test environment. |
| NFR-003 | Reliability | Failed transactions shall not cause partial data persistence. |
| NFR-004 | Data Integrity | Concurrent booking requests shall not result in double booking. |
| NFR-005 | Security | Database queries shall use parameterized statements. |
| NFR-006 | Security | Invalid user input shall not cause unhandled server errors. |
| NFR-007 | Security | Simulation clock modification shall be disabled in normal mode. |
| NFR-008 | Usability | Validation errors shall display clear and understandable messages. |
| NFR-009 | Usability | Unavailable seats shall be visually distinguishable from available seats. |
| NFR-010 | Compatibility | Core workflows shall function in Chromium and Firefox. |
| NFR-011 | Maintainability | Business logic shall be separated from API routes and UI components. |
| NFR-012 | Testability | Tests shall support isolated databases and repeatable execution. |
| NFR-013 | Testability | Time-dependent operations shall support controlled simulation. |
| NFR-014 | Accessibility | Core forms shall support keyboard navigation and associated input labels. |

## Scope and Limitations

- The application is designed for local testing.
- Production-level scalability and security are outside the v0.1 scope.
- Performance targets apply to the seeded local database and single-user execution.
- Real payment processing and authentication are outside the current scope.
