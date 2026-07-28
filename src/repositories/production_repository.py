from datetime import datetime

from database.connection import get_connection
from models.production import Production


class ProductionRepository:

    def create(
        self,
        production
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            INSERT INTO productions
            (
                recipe_id,
                recipe_name,
                quantity,
                unit_sale_price,
                unit_cost,
                unit_profit,
                profit_margin,
                total_cost,
                total_income,
                total_profit,
                production_date,
                status,
                cancel_reason
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                production.recipe_id,
                production.recipe_name,
                production.quantity,
                production.unit_sale_price,
                production.unit_cost,
                production.unit_profit,
                production.profit_margin,
                production.total_cost,
                production.total_income,
                production.total_profit,
                production.production_date.isoformat(),
                production.status,
                production.cancel_reason
            )
        )


        production_id = cursor.lastrowid


        for supply in production.supplies_used:

            cursor.execute(
                """
                INSERT INTO production_supplies
                (
                    production_id,
                    supply_id,
                    supply_name,
                    quantity,
                    unit,
                    unit_price,
                    total_cost
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    production_id,
                    supply["supply_id"],
                    supply["supply_name"],
                    supply["quantity"],
                    supply["unit"],
                    supply["unit_price"],
                    supply["total_cost"]
                )
            )


        connection.commit()

        connection.close()


        production.id = production_id



    def get_all(self):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            SELECT
                id,
                recipe_id,
                recipe_name,
                quantity,
                unit_sale_price,
                unit_cost,
                unit_profit,
                profit_margin,
                total_cost,
                total_income,
                total_profit,
                production_date,
                status,
                cancel_reason
            FROM productions
            ORDER BY production_date DESC
            """
        )


        rows = cursor.fetchall()

        connection.close()


        productions = []


        for row in rows:

            production = Production(
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6],
                row[7],
                row[8],
                row[9],
                row[10],
                [],
                datetime.fromisoformat(row[11]),
                row[12],
                row[13]
            )


            production.id = row[0]


            productions.append(
                production
            )


        return productions



    def get_by_date_range(
        self,
        start_date,
        end_date
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            SELECT
                id,
                recipe_id,
                recipe_name,
                quantity,
                unit_sale_price,
                unit_cost,
                unit_profit,
                profit_margin,
                total_cost,
                total_income,
                total_profit,
                production_date,
                status,
                cancel_reason
            FROM productions
            WHERE production_date >= ?
            AND production_date <= ?
            ORDER BY production_date DESC
            """,
            (
                start_date,
                end_date
            )
        )


        rows = cursor.fetchall()

        connection.close()


        productions = []


        for row in rows:

            production = Production(
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6],
                row[7],
                row[8],
                row[9],
                row[10],
                [],
                datetime.fromisoformat(row[11]),
                row[12],
                row[13]
            )


            production.id = row[0]


            productions.append(
                production
            )


        return productions



    def get_by_id(
        self,
        production_id
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            SELECT
                id,
                recipe_id,
                recipe_name,
                quantity,
                unit_sale_price,
                unit_cost,
                unit_profit,
                profit_margin,
                total_cost,
                total_income,
                total_profit,
                production_date,
                status,
                cancel_reason
            FROM productions
            WHERE id = ?
            """,
            (
                production_id,
            )
        )


        row = cursor.fetchone()


        if row is None:

            connection.close()

            return None



        cursor.execute(
            """
            SELECT
                supply_id,
                supply_name,
                quantity,
                unit,
                unit_price,
                total_cost
            FROM production_supplies
            WHERE production_id = ?
            """,
            (
                production_id,
            )
        )


        supply_rows = cursor.fetchall()


        connection.close()


        supplies_used = []


        for supply_row in supply_rows:

            supplies_used.append(
                {
                    "supply_id": supply_row[0],
                    "supply_name": supply_row[1],
                    "quantity": supply_row[2],
                    "unit": supply_row[3],
                    "unit_price": supply_row[4],
                    "total_cost": supply_row[5]
                }
            )



        production = Production(
            row[1],
            row[2],
            row[3],
            row[4],
            row[5],
            row[6],
            row[7],
            row[8],
            row[9],
            row[10],
            supplies_used,
            datetime.fromisoformat(row[11]),
            row[12],
            row[13]
        )


        production.id = row[0]


        return production



    def cancel(
        self,
        production_id,
        reason
    ):

        connection = get_connection()
        cursor = connection.cursor()


        cursor.execute(
            """
            UPDATE productions
            SET
                status = ?,
                cancel_reason = ?
            WHERE id = ?
            """,
            (
                "cancelled",
                reason,
                production_id
            )
        )


        connection.commit()

        connection.close()