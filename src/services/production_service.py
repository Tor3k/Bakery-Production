from models.production import Production
from services.recipe_service import RecipeService


class ProductionService:

    def __init__(self):

        self.recipe_service = RecipeService()



    def create_production(
        self,
        recipe,
        supplies,
        quantity,
        sale_price=None
    ):

        if quantity <= 0:

            return None



        recipe_total_cost = self.recipe_service.calculate_recipe_cost(
            recipe,
            supplies
        )



        if recipe.yield_quantity <= 0:

            return None



        unit_cost = (
            recipe_total_cost /
            recipe.yield_quantity
        )



        if sale_price is None:

            unit_sale_price = (
                recipe.unit_sale_price
            )

        else:

            unit_sale_price = sale_price



        unit_profit = (
            unit_sale_price -
            unit_cost
        )



        if unit_sale_price > 0:

            profit_margin = (
                unit_profit /
                unit_sale_price
            ) * 100

        else:

            profit_margin = 0



        total_cost = (
            unit_cost *
            quantity
        )



        total_income = (
            unit_sale_price *
            quantity
        )



        total_profit = (
            total_income -
            total_cost
        )



        supplies_used = self._get_supplies_used(
            recipe,
            supplies,
            quantity
        )



        return Production(
            recipe.id,
            recipe.name,
            quantity,
            unit_sale_price,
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



        if recipe.yield_quantity <= 0:

            return supplies_used



        factor = (
            quantity /
            recipe.yield_quantity
        )



        for recipe_supply in recipe.supplies:


            supply = supplies.get(
                recipe_supply.supply_id
            )



            if supply is None:

                continue



            unit_price = supply.calculate_unit_price()



            used_quantity = (
                recipe_supply.quantity *
                factor
            )



            supplies_used.append(
                {
                    "supply_id": supply.id,
                    "supply_name": supply.name,
                    "presentation_format": supply.presentation_format,
                    "quantity": used_quantity,
                    "unit": supply.unit,
                    "unit_price": unit_price,
                    "total_cost": unit_price * used_quantity
                }
            )



        return supplies_used