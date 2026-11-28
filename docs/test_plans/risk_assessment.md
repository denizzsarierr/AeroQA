# ApronQA – Risk Assessment

Version: 0.1.0

## 1. Risk Assessment Method

Risk Score = Likelihood × Impact

Both factors are rated from 1 to 5.

| Score | Risk Level |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–15 | High |
| 16–25 | Critical |

## 2. Risk Register

| ID | Risk | Likelihood | Impact | Score | Level |
|---|---|---:|---:|---:|---|
| R-001 | Incorrect flight search results | 2 | 3 | 6 | Medium |
| R-002 | Invalid passenger data accepted | 3 | 4 | 12 | High |
| R-003 | Incorrect seat availability | 3 | 4 | 12 | High |
| R-004 | Double booking of a seat | 4 | 5 | 20 | Critical |
| R-005 | Incorrect price calculation | 3 | 5 | 15 | High |
| R-006 | Booking confirmed after failed payment | 3 | 5 | 15 | High |
| R-007 | Partial records after transaction failure | 3 | 5 | 15 | High |
| R-008 | Incorrect check-in time validation | 4 | 4 | 16 | Critical |
| R-009 | Boarding pass accepted for the wrong flight | 3 | 5 | 15 | High |
| R-010 | Duplicate boarding accepted | 3 | 5 | 15 | High |
| R-011 | Boarding outside the allowed time window | 4 | 4 | 16 | Critical |
| R-012 | Invalid boarding token accepted | 3 | 5 | 15 | High |
| R-013 | Unhandled server errors | 3 | 4 | 12 | High |
| R-014 | Poor browser compatibility | 2 | 3 | 6 | Medium |
| R-015 | Unclear validation messages | 3 | 2 | 6 | Medium |
| R-016 | Unauthorized simulation clock modification | 2 | 5 | 10 | High |

## 3. Risk Mitigation

| Risk | Testing Approach |
|---|---|
| R-001 | Functional and negative testing |
| R-002 | Boundary value and equivalence partitioning |
| R-003 | API and UI integration testing |
| R-004 | Concurrent booking testing |
| R-005 | Boundary value and pricing verification |
| R-006 | Failed payment testing |
| R-007 | Database rollback testing |
| R-008 | Time boundary testing |
| R-009 | Flight and boarding token mismatch testing |
| R-010 | Repeated boarding requests |
| R-011 | Time boundary testing |
| R-012 | Invalid token testing |
| R-013 | Invalid input and exception testing |
| R-014 | Cross-browser testing |
| R-015 | Manual usability testing |
| R-016 | Normal-mode access restriction testing |

## 4. Testing Priority

Critical risks shall be tested first, followed by
high, medium and low risks.

Critical and high-risk scenarios shall be prioritized
for regression automation.

## 5. Assessment Limitations

Risk scores are qualitative estimates based on
potential business impact and technical complexity.
They do not represent measured failure probabilities.
