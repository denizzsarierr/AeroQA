
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from app import create_app
from app.database import init_db, get_db
from app.seed import seed_db
from app.services.booking_service import create_booking
from app.services.checkin_service import create_checkin
from app.services.boarding_service import (
    get_boarding_pass,
    board_passenger,
    BoardingConflictError
)


with TemporaryDirectory() as directory:
    app = create_app({
        "TESTING": True,
        "DATABASE": Path(directory) / "test.db"
    })

    with app.app_context():
        init_db()
        seed_db()

        booking = create_booking({
            "flight_id": 1,
            "seat_id": 1,
            "baggage_weight": 10,
            "payment_result": "success",
            "passenger": {
                "first_name": "John",
                "last_name": "Smith",
                "email": "john@example.com",
                "date_of_birth": "2000-05-15"
            }
        })

        booking_id = booking["booking_id"]

        assert booking["status"] == "confirmed"
        print("[PASS] Booking confirmed")

        checkin = create_checkin(
            booking_id,
            now=datetime(
                2027, 1, 14, 12, 0,
                tzinfo=timezone.utc
            )
        )

        assert checkin["status"] == "checked_in"
        print("[PASS] Online check-in completed")

        boarding_pass = get_boarding_pass(booking_id)
        token = boarding_pass["boarding_token"]

        assert token == checkin["boarding_token"]
        print("[PASS] Boarding pass retrieved")

        boarding_time = datetime(
            2027, 1, 15, 7, 30,
            tzinfo=timezone.utc
        )

        # Wrong flight
        try:
            board_passenger(token, 2, now=boarding_time)
        except ValueError as error:
            assert str(error) == (
                "Boarding pass belongs to another flight."
            )
            print("[PASS] Wrong flight rejected")
        else:
            raise AssertionError("Wrong flight accepted")

        # Early boarding
        try:
            board_passenger(
                token,
                1,
                now=datetime(
                    2027, 1, 15, 7, 0,
                    tzinfo=timezone.utc
                )
            )
        except ValueError as error:
            assert str(error) == "Boarding is not open yet."
            print("[PASS] Early boarding rejected")
        else:
            raise AssertionError("Early boarding accepted")

        assert get_boarding_pass(
            booking_id
        )["status"] == "checked_in"

        # Successful boarding
        result = board_passenger(
            token,
            1,
            now=boarding_time
        )

        assert result["status"] == "boarded"
        print("[PASS] Passenger boarded")

        # Duplicate boarding
        try:
            board_passenger(token, 1, now=boarding_time)
        except BoardingConflictError:
            print("[PASS] Duplicate boarding rejected")
        else:
            raise AssertionError("Duplicate boarding accepted")

        # Database verification
        record = get_db().execute(
            """
            SELECT status, boarded_at
            FROM check_ins
            WHERE booking_id = ?
            """,
            (booking_id,)
        ).fetchone()

        assert record["status"] == "boarded"
        assert record["boarded_at"] == boarding_time.isoformat()

        print("[PASS] Database state verified")
        print("\nAll boarding smoke checks passed.")
