from pathlib import Path
from tempfile import TemporaryDirectory

from app import create_app
from app.database import init_db
from app.seed import seed_db


if __name__ == "__main__":

    with TemporaryDirectory() as directory:

        app = create_app({
            "DATABASE": Path(directory) / "smoke.db",
            "SIMULATION_MODE": True
        })

        with app.app_context():
            init_db()
            seed_db()

        print("ApronQA Smoke Test Environment")
        print("Temporary database initialized.")

        app.run(
            host="127.0.0.1",
            port=5001,
            debug=False
        )