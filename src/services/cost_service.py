class CostService:

    def calculate_recipe_cost(self, recipe):

        total_cost = 0

        for item in recipe.ingredients:

            ingredient = item.ingredient
            quantity = item.quantity

            cost = ingredient.calculate_unit_cost() * quantity

            total_cost += cost

        return total_cost


    def calculate_unit_cost(self, recipe):

        total_cost = self.calculate_recipe_cost(recipe)

        return total_cost / recipe.production_quantity