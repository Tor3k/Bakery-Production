from repositories.recipe_repository import RecipeRepository
from repositories.supply_repository import SupplyRepository
from repositories.production_repository import ProductionRepository

from services.production_service import ProductionService

from models.recipe import Recipe


class ProductionController:

    def __init__(self):

        self.recipe_repository = RecipeRepository()
        self.supply_repository = SupplyRepository()
        self.production_repository = ProductionRepository()

        self.production_service = ProductionService()



    def get_recipes(self):

        return self.recipe_repository.get_all()



    def get_recipe_by_id(
        self,
        recipe_id
    ):

        return self.recipe_repository.get_by_id(
            recipe_id
        )



    def get_recipe_complete(
        self,
        recipe_id
    ):

        recipe_data = self.recipe_repository.get_by_id(
            recipe_id
        )


        if recipe_data is None:

            return None, None



        recipe_supplies = self.recipe_repository.get_supplies(
            recipe_id
        )


        supplies = {}


        for recipe_supply in recipe_supplies:

            supply = self.supply_repository.get_by_id(
                recipe_supply.supply_id
            )


            if supply:

                supplies[
                    recipe_supply.supply_id
                ] = supply



        recipe = Recipe(
            recipe_data[1],
            recipe_data[2],
            recipe_data[3]
        )


        recipe.id = recipe_data[0]



        for recipe_supply in recipe_supplies:

            recipe.add_supply(
                recipe_supply.supply_id,
                recipe_supply.quantity
            )



        return recipe, supplies



    def create_production(
        self,
        recipe_id,
        quantity,
        sale_price=None
    ):

        recipe, supplies = self.get_recipe_complete(
            recipe_id
        )


        if recipe is None:

            return None



        production = self.production_service.create_production(
            recipe,
            supplies,
            quantity,
            sale_price
        )


        return production



    def save_production(
        self,
        production
    ):

        self.production_repository.create(
            production
        )



    def get_history(self):

        return self.production_repository.get_all()



    def get_productions_by_date(
        self,
        start_date,
        end_date
    ):

        return self.production_repository.get_by_date_range(
            start_date,
            end_date
        )



    def get_production_by_id(
        self,
        production_id
    ):

        return self.production_repository.get_by_id(
            production_id
        )



    def cancel_production(
        self,
        production_id,
        reason
    ):

        self.production_repository.cancel(
            production_id,
            reason
        )



    # Métodos consola


    def show_recipes(self):

        recipes = self.get_recipes()


        if not recipes:

            print(
                "\nNo hay recetas registradas."
            )

            return



        print(
            "\n=== Recetas disponibles ==="
        )


        for recipe in recipes:

            print(
                f"{recipe[0]}. {recipe[1]}"
            )



    def show_history(self):

        productions = self.get_history()


        if not productions:

            print(
                "\nNo hay producciones registradas."
            )

            return



        print(
            "\n=== Historial de Producción ==="
        )


        for production in productions:

            print(
                "\n" + "-" * 40
            )

            print(
                f"ID: {production.id}"
            )

            print(
                f"Receta: {production.recipe_name}"
            )

            print(
                f"Cantidad: {production.quantity}"
            )

            print(
                f"Estado: {production.status}"
            )


            if production.cancel_reason:

                print(
                    f"Motivo cancelación: {production.cancel_reason}"
                )


            print(
                f"Costo total: ${production.total_cost:.0f}"
            )

            print(
                f"Venta total: ${production.total_income:.0f}"
            )

            print(
                f"Ganancia total: ${production.total_profit:.0f}"
            )

            print(
                f"Fecha: {production.production_date}"
            )

            print(
                "-" * 40
            )