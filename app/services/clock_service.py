from datetime import datetime, timezone

from flask import current_app


def get_current_time():
    if current_app.config["SIMULATION_MODE"]:
        simulated_time = current_app.config["SIMULATION_TIME"]

        if simulated_time is not None:
            return simulated_time

    return datetime.now(timezone.utc)


def set_simulation_time(value):
    if not current_app.config["SIMULATION_MODE"]:
        raise PermissionError("Simulation mode is disabled.")

    if not isinstance(value, str):
        raise ValueError("Invalid simulation time.")

    try:
        simulated_time = datetime.fromisoformat(value)

        if simulated_time.tzinfo is None:
            raise ValueError

        simulated_time = simulated_time.astimezone(timezone.utc)

    except ValueError:
        raise ValueError("Invalid simulation time format.")

    current_app.config["SIMULATION_TIME"] = simulated_time

    return simulated_time


def reset_simulation_time():
    if not current_app.config["SIMULATION_MODE"]:
        raise PermissionError("Simulation mode is disabled.")

    current_app.config["SIMULATION_TIME"] = None
