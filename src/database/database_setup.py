from database.connection import get_connection


def create_tables():

    connection = get_connection()
    cursor = connection.cursor()


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS supplies (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            brand TEXT,

            presentation_quantity REAL NOT NULL,

            unit TEXT NOT NULL,

            price REAL NOT NULL,

            presentation_format TEXT NOT NULL
        )
        """
    )


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS recipes (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            yield_quantity INTEGER NOT NULL,

            unit_sale_price REAL NOT NULL
        )
        """
    )


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS recipe_supplies (

            recipe_id INTEGER NOT NULL,

            supply_id INTEGER NOT NULL,

            quantity REAL NOT NULL,

            PRIMARY KEY (
                recipe_id,
                supply_id
            ),

            FOREIGN KEY (recipe_id)
                REFERENCES recipes(id),

            FOREIGN KEY (supply_id)
                REFERENCES supplies(id)
        )
        """
    )


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS productions (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            recipe_id INTEGER NOT NULL,

            recipe_name TEXT NOT NULL,

            quantity INTEGER NOT NULL,

            unit_sale_price REAL NOT NULL,

            unit_cost REAL NOT NULL,

            unit_profit REAL NOT NULL,

            profit_margin REAL NOT NULL,

            total_cost REAL NOT NULL,

            total_income REAL NOT NULL,

            total_profit REAL NOT NULL,

            production_date TEXT NOT NULL,

            status TEXT NOT NULL DEFAULT 'completed',

            cancel_reason TEXT,

            FOREIGN KEY (recipe_id)
                REFERENCES recipes(id)
        )
        """
    )


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS production_supplies (

            production_id INTEGER NOT NULL,

            supply_id INTEGER NOT NULL,

            supply_name TEXT NOT NULL,

            quantity REAL NOT NULL,

            unit TEXT NOT NULL,

            unit_price REAL NOT NULL,

            total_cost REAL NOT NULL,

            PRIMARY KEY (
                production_id,
                supply_id
            ),

            FOREIGN KEY (production_id)
                REFERENCES productions(id),

            FOREIGN KEY (supply_id)
                REFERENCES supplies(id)
        )
        """
    )


    connection.commit()

    connection.close()