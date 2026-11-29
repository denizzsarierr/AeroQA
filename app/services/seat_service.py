from app.database import get_db


def get_flight_seats(flight_id):
    
    if type(flight_id) is not int or not 1 <= flight_id <= 2**63 - 1:
        raise ValueError("Invalid flight ID.")
    db = get_db()

    flight = db.execute(
        "SELECT id FROM flights WHERE id = ?",
        (flight_id,)
    ).fetchone()

    if flight is None:
        raise LookupError("Flight not found.")

    seats = db.execute(
        """
        SELECT
            s.id,
            s.flight_id,
            s.seat_number,
            s.seat_price,
            CASE
                WHEN b.id IS NULL THEN 1
                ELSE 0
            END AS available
        FROM seats s
        LEFT JOIN bookings b
            ON s.id = b.seat_id
            AND b.status = 'confirmed'
        WHERE s.flight_id = ?
        ORDER BY s.id
        """,
        (flight_id,)
    ).fetchall()

    result = []

    for seat in seats:
        item = dict(seat)
        item["available"] = bool(item["available"])
        result.append(item)

    return result


def validate_seat(flight_id, seat_id):
    db = get_db()

    seat = db.execute(
        "SELECT * FROM seats WHERE id = ?",
        (seat_id,)
    ).fetchone()

    if seat is None:
        raise LookupError("Seat not found.")

    if seat["flight_id"] != flight_id:
        raise ValueError(
            "Seat does not belong to the selected flight."
        )

    booking = db.execute(
        """
        SELECT id FROM bookings
        WHERE seat_id = ?
        AND status = 'confirmed'
        """,
        (seat_id,)
    ).fetchone()

    if booking is not None:
        raise ValueError("Seat is not available.")

    return dict(seat)
