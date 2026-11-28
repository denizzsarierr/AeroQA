from flask import Blueprint, jsonify, render_template, request
from app.services.flight_service import search_flights
from app.services.passenger_service import validate_passenger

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
