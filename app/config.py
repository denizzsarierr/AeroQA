from pathlib import Path


class Config:
    BASE_DIR = Path(__file__).resolve().parent.parent
    DATABASE = BASE_DIR / "instance" / "apronqa.db"
    TESTING = False
    SIMULATION_MODE = False
    SIMULATION_TIME = None