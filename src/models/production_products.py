from database.connection import get_connection


def create_tables():

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS products (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            brand TEXT,

            presentation_quantity REAL NOT NULL,

            unit TEXT NOT NULL,

            price REAL NOT NULL
        )
        """
    )


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS recipes (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            sale_price REAL NOT NULL
        )
        """
    )


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS recipe_products (

            recipe_id INTEGER NOT NULL,

            product_id INTEGER NOT NULL,

            quantity REAL NOT NULL,

            PRIMARY KEY (recipe_id, product_id),

            FOREIGN KEY (recipe_id)
                REFERENCES recipes(id),

            FOREIGN KEY (product_id)
                REFERENCES products(id)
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

            total_cost REAL NOT NULL,

            total_income REAL NOT NULL,

            total_profit REAL NOT NULL,

            production_date TEXT NOT NULL,

            FOREIGN KEY (recipe_id)
                REFERENCES recipes(id)
        )
        """
    )


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS production_products (

            production_id INTEGER NOT NULL,

            product_id INTEGER NOT NULL,

            product_name TEXT NOT NULL,

            quantity REAL NOT NULL,

            unit TEXT NOT NULL,

            unit_price REAL NOT NULL,

            PRIMARY KEY (production_id, product_id),

            FOREIGN KEY (production_id)
                REFERENCES productions(id),

            FOREIGN KEY (product_id)
                REFERENCES products(id)
        )
        """
    )


    connection.commit()

    connection.close()