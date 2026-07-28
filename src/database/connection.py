from pathlib import Path
import sqlite3
import os


APP_NAME = "Bakery Production"


if os.name == "nt":

    BASE_DIR = Path(
        os.getenv("LOCALAPPDATA")
    ) / APP_NAME

else:

    BASE_DIR = Path.home() / APP_NAME



DATA_DIR = BASE_DIR / "data"

DATABASE_PATH = DATA_DIR / "bakery.db"



def database_exists():

    return DATABASE_PATH.exists()



def get_connection():

    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )


    connection = sqlite3.connect(
        DATABASE_PATH
    )


    connection.execute(
        "PRAGMA foreign_keys = ON"
    )


    return connection