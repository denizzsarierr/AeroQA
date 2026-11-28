
import click
from app.database import get_db


FLIGHTS = [
    ("AQ101", "WRO", "STN", "2027-01-15T08:00:00", 12900),
    ("AQ102", "WRO", "STN", "2027-01-15T18:30:00", 15900),
    ("AQ103", "WRO", "BCN", "2027-01-15T10:15:00", 19900),
    ("AQ104", "WRO", "FCO", "2027-01-16T12:00:00", 17900),
    ("AQ105", "STN", "WRO", "2027-01-16T09:30:00", 13900),
    ("AQ106", "BCN", "WRO", "2027-01-17T14:00:00", 18900),
    ("AQ107", "WAW", "STN", "2027-01-15T07:00:00", 14900),
    ("AQ108", "WAW", "FCO", "2027-01-16T16:00:00", 20900),
]


def seed_db():
    db = get_db()

    db.executemany(
        """
        INSERT INTO flights (
            flight_number, origin, destination,
            departure_time, base_price
        )
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(flight_number) DO NOTHING
        """,
        FLIGHTS
    )

    flights = db.execute(
        "SELECT id FROM flights"
    ).fetchall()

    for flight in flights:
        for row in range(1, 11):
            for letter in "ABCDEF":
                seat_number = f"{row}{letter}"
                seat_price = 2500 if row <= 2 else 1000

                db.execute(
                    """
                    INSERT INTO seats (
                        flight_id, seat_number, seat_price
                    )
                    VALUES (?, ?, ?)
                    ON CONFLICT(flight_id, seat_number)
                    DO NOTHING
                    """,
                    (flight["id"], seat_number, seat_price)
                )

    db.commit()


@click.command("seed-db")
def seed_db_command():
    seed_db()
    click.echo("Sample data inserted successfully.")
