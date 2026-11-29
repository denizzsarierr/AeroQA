# ApronQA – Simulation Clock and System Health

Version: 0.1.0
Requirements: FR-018, FR-019, FR-020
Business Rules: BR-SM-01–05

## Preconditions

- Isolated test environment is running.
- Normal application environment is available.

## Test Cases

| Test ID | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-SM-001 | Simulation disabled by default | HTTP 403 | HTTP 403: Simulation mode is disabled. | PASS |
| TC-SM-002 | Set valid simulation time | HTTP 200; simulated time updated | HTTP 200: Correct simulation time returned. | PASS |
| TC-SM-003 | Invalid simulation time | HTTP 400 | Both invalid requests returned HTTP 400. | PASS |
| TC-SM-004 | Simulation time integration | Check-in and boarding use simulated time | Verified through TC-CI-003, TC-CI-005, TC-BD-006 and TC-BD-007. | PASS |
| TC-SM-005 | Reset simulation clock | Real UTC time restored | HTTP 200: Current UTC time returned with simulated set to false. | PASS |
| TC-SY-001 | System health | HTTP 200; healthy status | HTTP 200: ApronQA v0.1.0 reported healthy. | PASS |

## Execution Summary

- Execution date: 2026-11-29
- Total: 6
- Passed: 6
- Failed: 0
- Blocked: 0
- Pass rate: 100%
- Defects observed: 0

