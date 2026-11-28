import sqlite3

from app.database import get_db
from app.services.passenger_service import validate_passenger
from app.services.pricing_service import calculate_total_price


class PaymentError(Exception):
    pass


class BookingConflictError(Exception):
    pass


def create_booking(data):
    if not isinstance(data, dict):
        raise ValueError("Invalid booking data.")

    flight_id = data.get("flight_id")
    seat_id = data.get("seat_id")
    baggage_weight = data.get("baggage_weight")
    payment_result = data.get("payment_result")

    if (
        type(flight_id) is not int
        or type(seat_id) is not int
        or flight_id <= 0
        or seat_id <= 0
    ):
        raise ValueError(
            "Valid flight_id and seat_id are required."
        )

    if payment_result not in ("success", "failure"):
        raise ValueError("Invalid payment result.")

    passenger = validate_passenger(
        data.get("passenger")
    )

    db = get_db()

    try:
        db.execute("BEGIN IMMEDIATE")

        pricing = calculate_total_price(
            flight_id,
            seat_id,
            baggage_weight
        )

        if payment_result == "failure":
            raise PaymentError("Payment failed.")

        passenger_cursor = db.execute(
            """
            INSERT INTO passengers (
                first_name,
                last_name,
                email,
                date_of_birth
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                passenger["first_name"],
                passenger["last_name"],
                passenger["email"],
                passenger["date_of_birth"]
            )
        )

        passenger_id = passenger_cursor.lastrowid

        booking_cursor = db.execute(
            """
            INSERT INTO bookings (
                passenger_id,
                seat_id,
                baggage_weight,
                total_price,
                status
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                passenger_id,
                seat_id,
                baggage_weight,
                pricing["total_price"],
                "confirmed"
            )
        )

        booking_id = booking_cursor.lastrowid

        db.commit()

    except sqlite3.IntegrityError as error:
        db.rollback()

        if "bookings.seat_id" in str(error):
            raise BookingConflictError(
                "Seat is already booked."
            ) from error

        raise

    except Exception:
        db.rollback()
        raise

    return {
        "booking_id": booking_id,
        "flight_id": flight_id,
        "seat_id": seat_id,
        "passenger_id": passenger_id,
        "total_price": pricing["total_price"],
        "currency": "PLN",
        "status": "confirmed"
    }


def get_booking(booking_id):
    db = get_db()

    booking = db.execute(
        """
        SELECT
            b.id AS booking_id,
            f.flight_number,
            f.origin,
            f.destination,
            f.departure_time,
            s.seat_number,
            b.baggage_weight,
            b.total_price,
            b.status,
            b.created_at
        FROM bookings b
        JOIN seats s ON b.seat_id = s.id
        JOIN flights f ON s.flight_id = f.id
        WHERE b.id = ?
        """,
        (booking_id,)
    ).fetchone()

    if booking is None:
        raise LookupError("Booking not found.")

    return dict(booking)
