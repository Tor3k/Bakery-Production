class RecipeService:

    def calculate_recipe_cost(
        self,
        recipe,
        supplies
    ):

        total_cost = 0

        for supply_id, quantity in recipe.supplies:

            supply = supplies.get(supply_id)

            if supply is None:
                continue

            unit_cost = supply.calculate_unit_price()

            total_cost += quantity * unit_cost

        return total_cost


    def calculate_profit(
        self,
        recipe_cost,
        sale_price
    ):

        return sale_price - recipe_cost