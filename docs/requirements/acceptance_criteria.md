# ApronQA – Acceptance Criteria

Version: 0.1.0

| ID | Requirement | Acceptance Criteria |
|---|---|---|
| AC-001 | FR-001 | Valid airport codes return matching flights with HTTP 200. |
| AC-002 | FR-002 | Flight results display correct routes, departure times and prices. |
| AC-003 | FR-003 | Valid passenger data is accepted; invalid data returns HTTP 400. |
| AC-004 | FR-004 | The seat map displays correct seat availability. |
| AC-005 | FR-005 | Unavailable seats cannot be selected or booked. |
| AC-006 | FR-006 | Numeric baggage weights from 0 to 20 kg are accepted; invalid values are rejected. |
| AC-007 | FR-007 | Total price matches the sum of flight, seat and baggage prices. |
| AC-008 | FR-008 | Successful and failed payment outcomes are handled correctly. |
| AC-009 | FR-009 | Successful payment returns HTTP 201 and creates a confirmed booking; failed payment creates no booking. |
| AC-010 | FR-010 | Multiple confirmed bookings for the same seat are prevented. |
| AC-011 | FR-011 | Existing bookings return correct details; unknown bookings return HTTP 404. |
| AC-012 | FR-012 | Confirmed bookings can check in from 24 hours until 2 hours before departure, excluding the closing boundary. |
| AC-013 | FR-013 | Repeated check-in requests return HTTP 409 without creating additional records. |
| AC-014 | FR-014 | Successful check-in generates a unique boarding token and retrievable boarding pass. |
| AC-015 | FR-015 | Invalid boarding tokens and mismatched flight IDs are rejected. |
| AC-016 | FR-016 | Boarding is allowed from 45 minutes until 15 minutes before departure, excluding the closing boundary. |
| AC-017 | FR-017 | Successful boarding updates the status to boarded; repeated boarding returns HTTP 409. |
| AC-018 | FR-018 | Simulation mode accepts valid timezone-aware timestamps and rejects clock modification in normal mode. |
| AC-019 | FR-019 | Resetting the simulation clock restores real UTC time. |
| AC-020 | FR-020 | The health endpoint returns HTTP 200 and healthy status. |

## Release Acceptance Criteria

| ID | Criteria |
|---|---|
| RAC-001 | All smoke tests must pass. |
| RAC-002 | All critical functional test cases must pass. |
| RAC-003 | No unresolved critical or high-severity defects. |
| RAC-004 | All functional requirements must be linked to test cases. |
| RAC-005 | All automated regression tests must pass. |
| RAC-006 | All test results and known limitations must be documented. |
| RAC-007 | All in-scope non-functional requirements must be verified. |
