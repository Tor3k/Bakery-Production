from models.production import Production
from services.recipe_service import RecipeService


class ProductionService:

    def __init__(self):

        self.recipe_service = RecipeService()


    def create_production(
        self,
        recipe,
        supplies,
        quantity
    ):

        unit_cost = self.recipe_service.calculate_recipe_cost(
            recipe,
            supplies
        )

        unit_profit = recipe.sale_price - unit_cost

        if unit_cost > 0:
            profit_margin = (unit_profit / unit_cost) * 100
        else:
            profit_margin = 0

        total_cost = unit_cost * quantity
        total_income = recipe.sale_price * quantity
        total_profit = total_income - total_cost

        supplies_used = self._get_supplies_used(
            recipe,
            supplies,
            quantity
        )

        return Production(
            recipe.id,
            recipe.name,
            quantity,
            recipe.sale_price,
            unit_cost,
            unit_profit,
            profit_margin,
            total_cost,
            total_income,
            total_profit,
            supplies_used
        )


    def _get_supplies_used(
        self,
        recipe,
        supplies,
        quantity
    ):

        supplies_used = []

        for supply_id, recipe_quantity in recipe.supplies:

            supply = supplies.get(supply_id)

            if supply is None:
                continue

            unit_price = supply.calculate_unit_price()
            used_quantity = recipe_quantity * quantity

            supplies_used.append(
                {
                    "supply_id": supply.id,
                    "supply_name": supply.name,
                    "quantity": used_quantity,
                    "unit": supply.unit,
                    "unit_price": unit_price,
                    "total_cost": unit_price * used_quantity
                }
            )

        return supplies_used