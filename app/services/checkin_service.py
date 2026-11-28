
import secrets

from datetime import datetime, timedelta, timezone

from app.database import get_db


CHECKIN_OPEN_HOURS = 24
CHECKIN_CLOSE_HOURS = 2


class CheckInConflictError(Exception):
    pass


def validate_checkin_window(departure_time, now):
    opens_at = departure_time - timedelta(
        hours=CHECKIN_OPEN_HOURS
    )

    closes_at = departure_time - timedelta(
        hours=CHECKIN_CLOSE_HOURS
    )

    if now < opens_at:
        raise ValueError("Check-in is not open yet.")

    if now >= closes_at:
        raise ValueError("Check-in is closed.")


def create_checkin(booking_id, now=None):
    if type(booking_id) is not int or booking_id <= 0:
        raise ValueError("Valid booking ID is required.")

    if now is None:
        now = datetime.now(timezone.utc)

    db = get_db()

    try:
        db.execute("BEGIN IMMEDIATE")

        booking = db.execute(
            """
            SELECT
                b.id,
                b.status,
                f.flight_number,
                f.departure_time,
                s.seat_number
            FROM bookings b
            JOIN seats s ON b.seat_id = s.id
            JOIN flights f ON s.flight_id = f.id
            WHERE b.id = ?
            """,
            (booking_id,)
        ).fetchone()

        if booking is None:
            raise LookupError("Booking not found.")

        if booking["status"] != "confirmed":
            raise ValueError("Booking is not confirmed.")

        existing = db.execute(
            """
            SELECT id FROM check_ins
            WHERE booking_id = ?
            """,
            (booking_id,)
        ).fetchone()

        if existing is not None:
            raise CheckInConflictError(
                "Booking is already checked in."
            )

        departure_time = datetime.fromisoformat(
            booking["departure_time"]
        )

        if departure_time.tzinfo is None:
            departure_time = departure_time.replace(
                tzinfo=timezone.utc
            )

        validate_checkin_window(departure_time, now)

        boarding_token = secrets.token_urlsafe(24)

        cursor = db.execute(
            """
            INSERT INTO check_ins (
                booking_id,
                boarding_token,
                status,
                checked_in_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                booking_id,
                boarding_token,
                "checked_in",
                now.isoformat()
            )
        )

        checkin_id = cursor.lastrowid

        db.commit()

    except Exception:
        db.rollback()
        raise

    return {
        "checkin_id": checkin_id,
        "booking_id": booking_id,
        "flight_number": booking["flight_number"],
        "seat_number": booking["seat_number"],
        "boarding_token": boarding_token,
        "status": "checked_in",
        "checked_in_at": now.isoformat()
    }
