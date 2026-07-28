from database.connection import get_connection
from models.recipe_supply import RecipeSupply


class RecipeRepository:

    def create(
        self,
        recipe
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            INSERT INTO recipes
            (
                name,
                yield_quantity,
                unit_sale_price
            )
            VALUES (?, ?, ?)
            """,
            (
                recipe.name,
                recipe.yield_quantity,
                recipe.unit_sale_price
            )
        )


        recipe_id = cursor.lastrowid


        for supply in recipe.supplies:

            cursor.execute(
                """
                INSERT INTO recipe_supplies
                (
                    recipe_id,
                    supply_id,
                    quantity
                )
                VALUES (?, ?, ?)
                """,
                (
                    recipe_id,
                    supply.supply_id,
                    supply.quantity
                )
            )


        connection.commit()
        connection.close()



    def get_all(self):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            SELECT
                id,
                name,
                yield_quantity,
                unit_sale_price
            FROM recipes
            ORDER BY id DESC
            """
        )


        recipes = cursor.fetchall()


        connection.close()


        return recipes



    def get_by_id(
        self,
        recipe_id
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            SELECT
                id,
                name,
                yield_quantity,
                unit_sale_price
            FROM recipes
            WHERE id = ?
            """,
            (
                recipe_id,
            )
        )


        recipe = cursor.fetchone()


        connection.close()


        return recipe



    def get_supplies(
        self,
        recipe_id
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            SELECT
                supply_id,
                quantity
            FROM recipe_supplies
            WHERE recipe_id = ?
            """,
            (
                recipe_id,
            )
        )


        rows = cursor.fetchall()


        connection.close()


        supplies = []


        for row in rows:

            supplies.append(
                RecipeSupply(
                    row[0],
                    row[1]
                )
            )


        return supplies



    def update(
        self,
        recipe_id,
        recipe
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            UPDATE recipes
            SET
                name = ?,
                yield_quantity = ?,
                unit_sale_price = ?
            WHERE id = ?
            """,
            (
                recipe.name,
                recipe.yield_quantity,
                recipe.unit_sale_price,
                recipe_id
            )
        )


        connection.commit()
        connection.close()



    def add_supply(
        self,
        recipe_id,
        supply_id,
        quantity
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            INSERT INTO recipe_supplies
            (
                recipe_id,
                supply_id,
                quantity
            )
            VALUES (?, ?, ?)
            """,
            (
                recipe_id,
                supply_id,
                quantity
            )
        )


        connection.commit()
        connection.close()



    def remove_supply(
        self,
        recipe_id,
        supply_id
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            DELETE FROM recipe_supplies
            WHERE recipe_id = ?
            AND supply_id = ?
            """,
            (
                recipe_id,
                supply_id
            )
        )


        connection.commit()
        connection.close()



    def update_supply_quantity(
        self,
        recipe_id,
        supply_id,
        quantity
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            UPDATE recipe_supplies
            SET quantity = ?
            WHERE recipe_id = ?
            AND supply_id = ?
            """,
            (
                quantity,
                recipe_id,
                supply_id
            )
        )


        connection.commit()
        connection.close()



    def get_recipe_detail(
        self,
        recipe_id
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            SELECT
                s.id,
                s.name,
                s.brand,
                s.presentation_quantity,
                s.unit,
                s.price,
                rs.quantity
            FROM recipe_supplies rs
            INNER JOIN supplies s
                ON rs.supply_id = s.id
            WHERE rs.recipe_id = ?
            ORDER BY s.name
            """,
            (
                recipe_id,
            )
        )


        supplies = cursor.fetchall()


        connection.close()


        return supplies