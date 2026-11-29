from flask import Blueprint, jsonify, render_template, request
from app.services.flight_service import search_flights
from app.services.passenger_service import validate_passenger
from app.services.seat_service import (
    get_flight_seats,
    validate_seat
)
from app.services.pricing_service import (
    calculate_total_price
)
from app.services.booking_service import (
    create_booking,
    get_booking,
    PaymentError,
    BookingConflictError
)
from app.services.checkin_service import (
    create_checkin,
    CheckInConflictError
)
from app.services.boarding_service import (
    get_boarding_pass,
    board_passenger,
    BoardingConflictError
)
from flask import current_app

from app.services.clock_service import (
    get_current_time,
    set_simulation_time,
    reset_simulation_time
)


main = Blueprint("main", __name__)


@main.get("/")
def index():
    return render_template("index.html")


@main.get("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "ApronQA",
        "version": "0.1.0"
    }), 200


@main.get("/api/flights")
def get_flights():
    origin = request.args.get("origin")
    destination = request.args.get("destination")

    try:
        flights = search_flights(origin, destination)

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    return jsonify({
        "count": len(flights),
        "flights": flights
    }), 200


@main.post("/api/passengers/validate")
def validate_passenger_route():
    data = request.get_json(silent=True)

    try:
        passenger = validate_passenger(data)

    except ValueError as error:
        return jsonify({
            "valid": False,
            "error": str(error)
        }), 400

    return jsonify({
        "valid": True,
        "passenger": passenger
    }), 200


@main.get("/api/flights/<int:flight_id>/seats")
def get_seats_route(flight_id):
    try:
        seats = get_flight_seats(flight_id)

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    except LookupError as error:
        return jsonify({
            "error": str(error)
        }), 404

    return jsonify({
        "flight_id": flight_id,
        "total_seats": len(seats),
        "available_seats": sum(
            seat["available"] for seat in seats
        ),
        "seats": seats
    }), 200



@main.post("/api/seats/validate")
def validate_seat_route():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "valid": False,
            "error": "Invalid request data."
        }), 400

    flight_id = data.get("flight_id")
    seat_id = data.get("seat_id")

    if (
        type(flight_id) is not int
        or type(seat_id) is not int
        or flight_id <= 0
        or seat_id <= 0
    ):
        return jsonify({
            "valid": False,
            "error": "Valid flight_id and seat_id are required."
        }), 400

    try:
        seat = validate_seat(flight_id, seat_id)

    except LookupError as error:
        return jsonify({
            "valid": False,
            "error": str(error)
        }), 404

    except ValueError as error:
        return jsonify({
            "valid": False,
            "error": str(error)
        }), 400

    return jsonify({
        "valid": True,
        "seat": seat
    }), 200



@main.post("/api/pricing/calculate")
def calculate_price_route():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request data."
        }), 400

    flight_id = data.get("flight_id")
    seat_id = data.get("seat_id")
    baggage_weight = data.get("baggage_weight")

    if (
        type(flight_id) is not int
        or type(seat_id) is not int
        or flight_id <= 0
        or seat_id <= 0
    ):
        return jsonify({
            "error": "Valid flight_id and seat_id are required."
        }), 400

    try:
        pricing = calculate_total_price(
            flight_id,
            seat_id,
            baggage_weight
        )

    except LookupError as error:
        return jsonify({
            "error": str(error)
        }), 404

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    return jsonify(pricing), 200



@main.post("/api/bookings")
def create_booking_route():
    data = request.get_json(silent=True)

    try:
        booking = create_booking(data)

    except PaymentError as error:
        return jsonify({
            "error": str(error)
        }), 402

    except BookingConflictError as error:
        return jsonify({
            "error": str(error)
        }), 409

    except LookupError as error:
        return jsonify({
            "error": str(error)
        }), 404

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    return jsonify(booking), 201



@main.get("/api/bookings/<int:booking_id>")
def get_booking_route(booking_id):
    try:
        booking = get_booking(booking_id)

    except LookupError as error:
        return jsonify({
            "error": str(error)
        }), 404

    return jsonify(booking), 200


@main.post("/api/checkins")
def create_checkin_route():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request data."
        }), 400

    try:
        checkin = create_checkin(
            data.get("booking_id"),
            now=get_current_time()
        )

    except CheckInConflictError as error:
        return jsonify({
            "error": str(error)
        }), 409

    except LookupError as error:
        return jsonify({
            "error": str(error)
        }), 404

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    return jsonify(checkin), 201


@main.get("/api/bookings/<int:booking_id>/boarding-pass")
def get_boarding_pass_route(booking_id):
    try:
        boarding_pass = get_boarding_pass(booking_id)

    except LookupError as error:
        return jsonify({
            "error": str(error)
        }), 404

    return jsonify(boarding_pass), 200


@main.post("/api/boarding")
def board_passenger_route():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request data."
        }), 400

    try:
        result = board_passenger(
            data.get("boarding_token"),
            data.get("flight_id"),
            now=get_current_time()
        )

    except BoardingConflictError as error:
        return jsonify({
            "error": str(error)
        }), 409

    except LookupError as error:
        return jsonify({
            "error": str(error)
        }), 404

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    return jsonify(result), 200


@main.get("/api/simulation/time")
def get_simulation_time_route():
    return jsonify({
        "enabled": current_app.config["SIMULATION_MODE"],
        "simulated": (
            current_app.config["SIMULATION_TIME"] is not None
        ),
        "current_time": get_current_time().isoformat()
    }), 200


@main.post("/api/simulation/time")
def set_simulation_time_route():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request data."
        }), 400

    try:
        simulated_time = set_simulation_time(
            data.get("time")
        )

    except PermissionError as error:
        return jsonify({"error": str(error)}), 403

    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    return jsonify({
        "current_time": simulated_time.isoformat(),
        "simulated": True
    }), 200


@main.delete("/api/simulation/time")
def reset_simulation_time_route():
    try:
        reset_simulation_time()

    except PermissionError as error:
        return jsonify({"error": str(error)}), 403

    return jsonify({
        "current_time": get_current_time().isoformat(),
        "simulated": False
    }), 200
