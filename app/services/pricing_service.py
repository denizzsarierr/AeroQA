import math

from app.database import get_db
from app.services.seat_service import validate_seat


MAX_BAGGAGE_WEIGHT = 20
LIGHT_BAGGAGE_LIMIT = 10

LIGHT_BAGGAGE_PRICE = 4000
HEAVY_BAGGAGE_PRICE = 8000


def calculate_baggage_price(weight):
    if type(weight) not in (int, float):
        raise ValueError(
            "Baggage weight must be numeric."
        )

    if not 0 <= weight <= MAX_BAGGAGE_WEIGHT:
        raise ValueError(
            "Baggage weight must be between 0 and 20 kg."
        )

    if not math.isfinite(weight):
        raise ValueError(
            "Baggage weight must be finite."
        )

    if weight == 0:
        return 0

    if weight <= LIGHT_BAGGAGE_LIMIT:
        return LIGHT_BAGGAGE_PRICE

    return HEAVY_BAGGAGE_PRICE


def calculate_total_price(flight_id, seat_id, baggage_weight):
    db = get_db()

    flight = db.execute(
        "SELECT * FROM flights WHERE id = ?",
        (flight_id,)
    ).fetchone()

    if flight is None:
        raise LookupError("Flight not found.")

    seat = validate_seat(flight_id, seat_id)

    flight_price = flight["base_price"]
    seat_price = seat["seat_price"]

    baggage_price = calculate_baggage_price(
        baggage_weight
    )

    total_price = (
        flight_price
        + seat_price
        + baggage_price
    )

    return {
        "flight_id": flight_id,
        "seat_id": seat_id,
        "baggage_weight": baggage_weight,
        "flight_price": flight_price,
        "seat_price": seat_price,
        "baggage_price": baggage_price,
        "total_price": total_price,
        "currency": "PLN"
    }
