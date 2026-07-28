from models.recipe import Recipe
from repositories.recipe_repository import RecipeRepository
from repositories.supply_repository import SupplyRepository


class RecipeGUIController:

    def __init__(self):

        self.recipe_repository = RecipeRepository()

        self.supply_repository = SupplyRepository()



    def get_recipes(self):

        return self.recipe_repository.get_all()



    def get_recipe_by_id(
        self,
        recipe_id
    ):

        return self.recipe_repository.get_by_id(
            recipe_id
        )



    def get_recipe_for_edit(
        self,
        recipe_id
    ):

        recipe = self.recipe_repository.get_by_id(
            recipe_id
        )


        if recipe is None:

            return None



        supplies = self.recipe_repository.get_recipe_detail(
            recipe_id
        )


        return {
            "recipe": recipe,
            "supplies": supplies
        }



    def get_supplies(self):

        return self.supply_repository.get_all()



    def get_supply_by_id(
        self,
        supply_id
    ):

        return self.supply_repository.get_by_id(
            supply_id
        )



    def get_recipe_supplies(
        self,
        recipe_id
    ):

        return self.recipe_repository.get_recipe_detail(
            recipe_id
        )



    def create_recipe(
        self,
        name,
        yield_quantity,
        unit_sale_price,
        supplies
    ):

        recipe = Recipe(
            name,
            yield_quantity,
            unit_sale_price
        )


        for supply in supplies:

            recipe.add_supply(
                supply.supply_id,
                supply.quantity
            )


        self.recipe_repository.create(
            recipe
        )



    def update_recipe(
        self,
        recipe_id,
        recipe
    ):

        self.recipe_repository.update(
            recipe_id,
            recipe
        )



    def add_supply_to_recipe(
        self,
        recipe_id,
        supply_id,
        quantity
    ):

        self.recipe_repository.add_supply(
            recipe_id,
            supply_id,
            quantity
        )



    def update_supply_quantity(
        self,
        recipe_id,
        supply_id,
        quantity
    ):

        self.recipe_repository.update_supply_quantity(
            recipe_id,
            supply_id,
            quantity
        )



    def remove_supply_from_recipe(
        self,
        recipe_id,
        supply_id
    ):

        self.recipe_repository.remove_supply(
            recipe_id,
            supply_id
        )