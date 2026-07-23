from database.connection import get_connection
from models.supply import Supply


class SupplyRepository:

    def create(self, supply):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO supplies
            (
                name,
                brand,
                presentation_quantity,
                unit,
                price
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                supply.name,
                supply.brand,
                supply.presentation_quantity,
                supply.unit,
                supply.price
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
                brand,
                presentation_quantity,
                unit,
                price
            FROM supplies
            ORDER BY id DESC
            """
        )

        rows = cursor.fetchall()

        connection.close()

        supplies = []

        for row in rows:

            supply = Supply(
                row[1],
                row[2],
                row[3],
                row[4],
                row[5]
            )

            supply.id = row[0]

            supplies.append(supply)

        return supplies


    def get_by_id(self, supply_id):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                id,
                name,
                brand,
                presentation_quantity,
                unit,
                price
            FROM supplies
            WHERE id = ?
            """,
            (supply_id,)
        )

        row = cursor.fetchone()

        connection.close()

        if row is None:
            return None

        supply = Supply(
            row[1],
            row[2],
            row[3],
            row[4],
            row[5]
        )

        supply.id = row[0]

        return supply


    def update(self, supply):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE supplies
            SET
                name = ?,
                brand = ?,
                presentation_quantity = ?,
                unit = ?,
                price = ?
            WHERE id = ?
            """,
            (
                supply.name,
                supply.brand,
                supply.presentation_quantity,
                supply.unit,
                supply.price,
                supply.id
            )
        )

        connection.commit()
        connection.close()