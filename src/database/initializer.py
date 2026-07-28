from database.connection import database_exists
from database.database_setup import create_tables



def initialize_database():

    if not database_exists():

        create_tables()