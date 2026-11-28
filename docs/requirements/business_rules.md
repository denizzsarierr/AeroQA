# ApronQA – Business Rules

Version: 0.1.0

## 1. Flight Search

| ID | Rule |
|---|---|
| BR-FS-01 | Origin and destination are required. |
| BR-FS-02 | Origin and destination must be different. |
| BR-FS-03 | Airport codes must contain exactly three letters. |
| BR-FS-04 | Only matching flights shall be returned. |
| BR-FS-05 | Airport codes are case-insensitive. |
| BR-FS-06 | No matching flights shall return an empty list. |
| BR-FS-07 | Results shall be sorted by departure time. |

## 2. Passenger Validation

| ID | Rule |
|---|---|
| BR-PV-01 | All passenger fields are required. |
| BR-PV-02 | First name must contain 2–50 characters. |
| BR-PV-03 | Last name must contain 2–50 characters. |
| BR-PV-04 | Names must not contain numbers or unsupported special characters. |
| BR-PV-05 | Email must have a valid basic format. |
| BR-PV-06 | Date of birth must follow YYYY-MM-DD format. |
| BR-PV-07 | Date of birth cannot be in the future. |
| BR-PV-08 | Passenger age must be between 18 and 120, inclusive, calculated on the current date. |

## 3. Seat Selection

| ID | Rule |
|---|---|
| BR-SS-01 | The selected flight must exist. |
| BR-SS-02 | The selected seat must exist. |
| BR-SS-03 | The seat must belong to the selected flight. |
| BR-SS-04 | Confirmed bookings make seats unavailable. |
| BR-SS-05 | Unavailable seats cannot be selected. |
| BR-SS-06 | Seat prices must be retrieved from the database. |
| BR-SS-07 | A seat cannot have multiple confirmed bookings. |

## 4. Baggage and Pricing

| ID | Rule |
|---|---|
| BR-BP-01 | Baggage weight must be a finite numeric value. |
| BR-BP-02 | Baggage weight must be between 0 and 20 kg, inclusive. |
| BR-BP-03 | Baggage weighing 0 kg is free. |
| BR-BP-04 | Baggage above 0 kg and up to 10 kg costs 40 PLN. |
| BR-BP-05 | Baggage above 10 kg and up to 20 kg costs 80 PLN. |
| BR-BP-06 | Total price equals flight price + seat price + baggage price. |
| BR-BP-07 | Prices must be calculated on the server. |
| BR-BP-08 | All monetary values must be stored as integer grosz. |

## 5. Booking and Payment

| ID | Rule |
|---|---|
| BR-BK-01 | Passenger information must be valid. |
| BR-BK-02 | Flight and seat selection must be valid. |
| BR-BK-03 | Baggage weight must be valid. |
| BR-BK-04 | The final price must be calculated by the backend. |
| BR-BK-05 | Successful payment creates a confirmed booking. |
| BR-BK-06 | Failed payment must not create a booking. |
| BR-BK-07 | Double booking of a seat is prohibited. |
| BR-BK-08 | Failed transactions must not leave partial records. |
| BR-BK-09 | Each booking must have a unique ID. |
| BR-BK-10 | Non-existent bookings must return HTTP 404. |

## 6. Online Check-in

| ID | Rule |
|---|---|
| BR-CI-01 | The booking must exist. |
| BR-CI-02 | Only confirmed bookings are eligible for check-in. |
| BR-CI-03 | Check-in opens exactly 24 hours before departure. |
| BR-CI-04 | Check-in closes exactly 2 hours before departure. |
| BR-CI-05 | Each booking can be checked in only once. |
| BR-CI-06 | Each boarding token must be unique. |
| BR-CI-07 | Successful check-in must be stored in the database. |
| BR-CI-08 | Failed check-in must not create a check-in record. |

## 7. Boarding

| ID | Rule |
|---|---|
| BR-BD-01 | The booking must be confirmed. |
| BR-BD-02 | The passenger must be checked in. |
| BR-BD-03 | The boarding token must be valid. |
| BR-BD-04 | The boarding pass must belong to the selected flight. |
| BR-BD-05 | Boarding opens exactly 45 minutes before departure. |
| BR-BD-06 | Boarding closes exactly 15 minutes before departure. |
| BR-BD-07 | Each passenger booking can be boarded only once. |
| BR-BD-08 | Successful boarding must update the passenger's check-in status. |
| BR-BD-09 | Failed boarding must not modify the check-in record. |
| BR-BD-10 | Boarding cannot occur before check-in. |

## 8. Simulation

| ID | Rule |
|---|---|
| BR-SM-01 | Simulation mode is disabled by default. |
| BR-SM-02 | Simulation time can only be modified in simulation mode. |
| BR-SM-03 | Simulation time must include timezone information. |
| BR-SM-04 | Check-in and boarding time validation must use the active clock. |
| BR-SM-05 | Resetting the simulation clock restores real UTC time. |

## 9. Scope and Assumptions

- All airline operations are simulated.
- Only adult passengers are supported.
- All flight operation times are in UTC.
- Opening time boundaries are inclusive.
- Closing time boundaries are exclusive.
- Payment processing does not involve real transactions.
- Pricing and operational rules are specific to ApronQA and do not represent actual airline policies.
