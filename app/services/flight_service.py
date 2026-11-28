
import re
from app.database import get_db


def search_flights(origin, destination):
    origin = (origin or "").strip().upper()
    destination = (destination or "").strip().upper()

    if not origin or not destination:
        raise ValueError(
            "Origin and destination are required."
        )

    if not re.fullmatch(r"[A-Z]{3}", origin):
        raise ValueError("Invalid origin airport code.")

    if not re.fullmatch(r"[A-Z]{3}", destination):
        raise ValueError("Invalid destination airport code.")

    if origin == destination:
        raise ValueError(
            "Origin and destination must be different."
        )

    db = get_db()

    flights = db.execute(
        """
        SELECT *
        FROM flights
        WHERE origin = ? AND destination = ?
        ORDER BY departure_time ASC, id ASC
        """,
        (origin, destination)
    ).fetchall()

    return [dict(flight) for flight in flights]
