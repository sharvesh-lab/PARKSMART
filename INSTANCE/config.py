import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "parksmart-development-key-change-before-production"
    )

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + (BASE_DIR / "parksmart.db").as_posix()
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False