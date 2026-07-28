class RecipeService:

    def calculate_recipe_cost(
        self,
        recipe,
        supplies
    ):

        total_cost = 0

        for recipe_supply in recipe.supplies:

            supply = supplies.get(
                recipe_supply.supply_id
            )

            if supply is None:
                continue


            unit_cost = supply.calculate_unit_price()


            total_cost += (
                recipe_supply.quantity *
                unit_cost
            )


        return total_cost


    def calculate_profit(
        self,
        recipe_cost,
        sale_price
    ):

        return sale_price - recipe_cost


    def calculate_profit_margin(
        self,
        recipe_cost,
        sale_price
    ):

        if recipe_cost <= 0:
            return 0


        profit = (
            sale_price -
            recipe_cost
        )


        return (
            profit /
            recipe_cost
        ) * 100