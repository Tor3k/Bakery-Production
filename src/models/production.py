from datetime import datetime


class Production:

    def __init__(
        self,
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
        supplies_used,
        production_date=None,
        status="completed",
        cancel_reason=None
    ):

        self.id = None

        self.recipe_id = recipe_id
        self.recipe_name = recipe_name

        self.quantity = quantity

        self.unit_sale_price = unit_sale_price
        self.unit_cost = unit_cost
        self.unit_profit = unit_profit
        self.profit_margin = profit_margin

        self.total_cost = total_cost
        self.total_income = total_income
        self.total_profit = total_profit

        self.supplies_used = supplies_used

        self.status = status

        self.cancel_reason = cancel_reason


        if production_date is None:

            self.production_date = datetime.now()

        else:

            self.production_date = production_date