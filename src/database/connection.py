from pathlib import Path
import sqlite3


BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATA_DIR = BASE_DIR / "data"

DATABASE_PATH = DATA_DIR / "bakery.db"



def database_exists():

    return DATABASE_PATH.exists()



def get_connection():

    DATA_DIR.mkdir(
        exist_ok=True
    )


    return sqlite3.connect(
        DATABASE_PATH
    )