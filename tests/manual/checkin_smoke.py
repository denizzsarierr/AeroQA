
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from app import create_app
from app.database import init_db
from app.seed import seed_db
from app.services.booking_service import create_booking
from app.services.checkin_service import create_checkin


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

        simulated_time = datetime(
            2027, 1, 14, 12, 0,
            tzinfo=timezone.utc
        )

        checkin = create_checkin(
            booking["booking_id"],
            now=simulated_time
        )

        print(checkin)
