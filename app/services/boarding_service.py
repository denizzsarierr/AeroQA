from datetime import datetime, timedelta, timezone

from app.database import get_db


BOARDING_OPEN_MINUTES = 45
BOARDING_CLOSE_MINUTES = 15


class BoardingConflictError(Exception):
    pass


def get_boarding_pass(booking_id):
    db = get_db()

    boarding_pass = db.execute(
        """
        SELECT
            c.booking_id,
            c.boarding_token,
            c.status,
            c.checked_in_at,
            c.boarded_at,
            p.first_name,
            p.last_name,
            f.id AS flight_id,
            f.flight_number,
            f.origin,
            f.destination,
            f.departure_time,
            s.seat_number
        FROM check_ins c
        JOIN bookings b ON c.booking_id = b.id
        JOIN passengers p ON b.passenger_id = p.id
        JOIN seats s ON b.seat_id = s.id
        JOIN flights f ON s.flight_id = f.id
        WHERE c.booking_id = ?
        AND b.status = 'confirmed'
        """,
        (booking_id,)
    ).fetchone()

    if boarding_pass is None:
        raise LookupError("Boarding pass not found.")

    return dict(boarding_pass)


def validate_boarding_window(departure_time, now):
    opens_at = departure_time - timedelta(
        minutes=BOARDING_OPEN_MINUTES
    )

    closes_at = departure_time - timedelta(
        minutes=BOARDING_CLOSE_MINUTES
    )

    if now < opens_at:
        raise ValueError("Boarding is not open yet.")

    if now >= closes_at:
        raise ValueError("Boarding is closed.")


def board_passenger(boarding_token, flight_id, now=None):
    if (
        not isinstance(boarding_token, str)
        or not boarding_token.strip()
    ):
        raise ValueError("Boarding token is required.")

    if type(flight_id) is not int or flight_id <= 0:
        raise ValueError("Valid flight ID is required.")

    if now is None:
        now = datetime.now(timezone.utc)

    db = get_db()

    try:
        db.execute("BEGIN IMMEDIATE")

        boarding_pass = db.execute(
            """
            SELECT
                c.id,
                c.booking_id,
                c.status,
                c.checked_in_at,
                b.status AS booking_status,
                f.id AS flight_id,
                f.flight_number,
                f.departure_time,
                s.seat_number
            FROM check_ins c
            JOIN bookings b ON c.booking_id = b.id
            JOIN seats s ON b.seat_id = s.id
            JOIN flights f ON s.flight_id = f.id
            WHERE c.boarding_token = ?
            """,
            (boarding_token,)
        ).fetchone()

        if boarding_pass is None:
            raise LookupError("Invalid boarding token.")

        if boarding_pass["booking_status"] != "confirmed":
            raise ValueError("Booking is not confirmed.")

        if boarding_pass["flight_id"] != flight_id:
            raise ValueError(
                "Boarding pass belongs to another flight."
            )

        if boarding_pass["status"] == "boarded":
            raise BoardingConflictError(
                "Passenger has already boarded."
            )

        departure_time = datetime.fromisoformat(
            boarding_pass["departure_time"]
        )

        if departure_time.tzinfo is None:
            departure_time = departure_time.replace(
                tzinfo=timezone.utc
            )

        validate_boarding_window(departure_time, now)

        checked_in_at = datetime.fromisoformat(
            boarding_pass["checked_in_at"]
        )

        if now < checked_in_at:
            raise ValueError(
                "Boarding cannot occur before check-in."
            )

        cursor = db.execute(
            """
            UPDATE check_ins
            SET status = 'boarded',
                boarded_at = ?
            WHERE id = ?
            AND status = 'checked_in'
            """,
            (
                now.isoformat(),
                boarding_pass["id"]
            )
        )

        if cursor.rowcount != 1:
            raise BoardingConflictError(
                "Passenger cannot be boarded."
            )

        db.commit()

    except Exception:
        db.rollback()
        raise

    return {
        "booking_id": boarding_pass["booking_id"],
        "flight_id": flight_id,
        "flight_number": boarding_pass["flight_number"],
        "seat_number": boarding_pass["seat_number"],
        "status": "boarded",
        "boarded_at": now.isoformat()
    }
