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
                price,
                presentation_format
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                supply.name,
                supply.brand,
                supply.presentation_quantity,
                supply.unit,
                supply.price,
                supply.presentation_format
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
                price,
                presentation_format
            FROM supplies
            ORDER BY id DESC
            """
        )


        rows = cursor.fetchall()

        connection.close()


        supplies = []


        for row in rows:

            supplies.append(
                self.row_to_supply(row)
            )


        return supplies


    def get_by_id(
        self,
        supply_id
    ):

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
                price,
                presentation_format
            FROM supplies
            WHERE id = ?
            """,
            (
                supply_id,
            )
        )


        row = cursor.fetchone()

        connection.close()


        if row is None:
            return None


        return self.row_to_supply(
            row
        )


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
                price = ?,
                presentation_format = ?
            WHERE id = ?
            """,
            (
                supply.name,
                supply.brand,
                supply.presentation_quantity,
                supply.unit,
                supply.price,
                supply.presentation_format,
                supply.id
            )
        )


        connection.commit()
        connection.close()


    def row_to_supply(
        self,
        row
    ):

        supply = Supply(
            row[1],
            row[2],
            row[3],
            row[4],
            row[5],
            row[6]
        )

        supply.id = row[0]

        return supply