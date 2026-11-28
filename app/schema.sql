
CREATE TABLE IF NOT EXISTS flights (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    flight_number TEXT NOT NULL UNIQUE,
    origin TEXT NOT NULL,
    destination TEXT NOT NULL,
    departure_time TEXT NOT NULL,
    base_price INTEGER NOT NULL CHECK (base_price >= 0),
    CHECK (origin != destination)
);

CREATE TABLE IF NOT EXISTS seats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    flight_id INTEGER NOT NULL,
    seat_number TEXT NOT NULL,
    seat_price INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (flight_id) REFERENCES flights(id),
    UNIQUE (flight_id, seat_number),
    CHECK (seat_price >= 0)
);

CREATE TABLE IF NOT EXISTS passengers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL,
    date_of_birth TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    passenger_id INTEGER NOT NULL,
    seat_id INTEGER NOT NULL,
    baggage_weight REAL NOT NULL DEFAULT 0,
    total_price INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (passenger_id) REFERENCES passengers(id),
    FOREIGN KEY (seat_id) REFERENCES seats(id),

    CHECK (baggage_weight BETWEEN 0 AND 20),
    CHECK (total_price >= 0),
    CHECK (status IN ('pending', 'confirmed', 'failed'))
);

CREATE UNIQUE INDEX IF NOT EXISTS unique_confirmed_seat
ON bookings(seat_id)
WHERE status = 'confirmed';


CREATE TABLE IF NOT EXISTS check_ins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    booking_id INTEGER NOT NULL UNIQUE,
    boarding_token TEXT NOT NULL UNIQUE,
    status TEXT NOT NULL DEFAULT 'checked_in',
    checked_in_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    boarded_at TEXT,

    FOREIGN KEY (booking_id) REFERENCES bookings(id),

    CHECK (status IN ('checked_in', 'boarded')),

    CHECK (
        (status = 'checked_in' AND boarded_at IS NULL)
        OR
        (status = 'boarded' AND boarded_at IS NOT NULL)
    )
);
