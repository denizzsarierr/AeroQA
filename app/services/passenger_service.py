
import re
from datetime import date


MIN_AGE = 18
MAX_AGE = 120
MIN_NAME_LENGTH = 2
MAX_NAME_LENGTH = 50


def calculate_age(date_of_birth):
    today = date.today()

    return (
        today.year - date_of_birth.year
        - (
            (today.month, today.day)
            < (date_of_birth.month, date_of_birth.day)
        )
    )


def validate_name(value, field_name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} is required.")

    value = value.strip()

    if not MIN_NAME_LENGTH <= len(value) <= MAX_NAME_LENGTH:
        raise ValueError(
            f"{field_name} must contain 2-50 characters."
        )

    if not value[0].isalpha() or not value[-1].isalpha():
        raise ValueError(f"{field_name} contains invalid characters.")

    if not all(
        char.isalpha() or char in " -'"
        for char in value
    ):
        raise ValueError(
            f"{field_name} contains invalid characters."
        )

    return value


def validate_email(email):
    if not isinstance(email, str) or not email.strip():
        raise ValueError("Email is required.")

    email = email.strip()

    pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"

    if not re.fullmatch(pattern, email):
        raise ValueError("Invalid email format.")

    return email


def validate_date_of_birth(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Date of birth is required.")

    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            raise ValueError

        birth_date = date.fromisoformat(value)

    except ValueError:
        raise ValueError(
            "Date of birth must use YYYY-MM-DD format."
        )

    if birth_date > date.today():
        raise ValueError(
            "Date of birth cannot be in the future."
        )

    age = calculate_age(birth_date)

    if not MIN_AGE <= age <= MAX_AGE:
        raise ValueError(
            "Passenger age must be between 18 and 120."
        )

    return birth_date.isoformat()


def validate_passenger(data):
    if not isinstance(data, dict):
        raise ValueError("Invalid passenger data.")

    return {
        "first_name": validate_name(
            data.get("first_name"), "First name"
        ),
        "last_name": validate_name(
            data.get("last_name"), "Last name"
        ),
        "email": validate_email(data.get("email")),
        "date_of_birth": validate_date_of_birth(
            data.get("date_of_birth")
        )
    }
