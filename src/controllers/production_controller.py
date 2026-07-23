from repositories.recipe_repository import RecipeRepository
from repositories.supply_repository import SupplyRepository
from repositories.production_repository import ProductionRepository
from services.production_service import ProductionService
from models.recipe import Recipe
from utils.input_validator import get_positive_integer


class ProductionController:

    def __init__(self):

        self.recipe_repository = RecipeRepository()
        self.supply_repository = SupplyRepository()
        self.production_repository = ProductionRepository()
        self.production_service = ProductionService()


    def create_production(self):

        self.show_recipes()

        recipe_id = get_positive_integer(
            "\nID de la receta: "
        )

        recipe_data = self.recipe_repository.get_by_id(
            recipe_id
        )

        if recipe_data is None:
            print("\nReceta no encontrada.")
            return

        recipe_supplies = self.recipe_repository.get_supplies(
            recipe_id
        )

        supplies = {}

        for supply_id, quantity in recipe_supplies:

            supply = self.supply_repository.get_by_id(
                supply_id
            )

            if supply:
                supplies[supply_id] = supply

        recipe = Recipe(
            recipe_data[1],
            recipe_data[2]
        )

        recipe.id = recipe_data[0]

        for supply_id, quantity in recipe_supplies:

            recipe.add_supply(
                supply_id,
                quantity
            )

        quantity = get_positive_integer(
            "\nCantidad a fabricar: "
        )

        production = self.production_service.create_production(
            recipe,
            supplies,
            quantity
        )

        self.show_production_summary(
            production
        )

        confirm = input(
            "\n¿Confirmar producción? (s/n): "
        )

        if confirm.lower() == "s":

            self.production_repository.create(
                production
            )

            print("\nProducción registrada correctamente.")

        else:

            print("\nProducción cancelada.")


    def show_recipes(self):

        recipes = self.recipe_repository.get_all()

        if not recipes:
            print("\nNo hay recetas registradas.")
            return

        print("\n=== Recetas disponibles ===")

        for recipe in recipes:

            print(
                f"{recipe[0]}. {recipe[1]}"
            )


    def show_history(self):

        productions = self.production_repository.get_all()

        if not productions:
            print("\nNo hay producciones registradas.")
            return

        print("\n=== Historial de Producción ===")

        for production in productions:

            print("\n" + "-" * 40)
            print(f"ID: {production.id}")
            print(f"Receta: {production.recipe_name}")
            print(f"Cantidad: {production.quantity}")
            print(f"Costo total: ${production.total_cost:.0f}")
            print(f"Venta total: ${production.total_income:.0f}")
            print(f"Ganancia total: ${production.total_profit:.0f}")
            print(f"Fecha: {production.production_date}")
            print("-" * 40)


    def show_production_detail(self):

        self.show_history()

        production_id = get_positive_integer(
            "\nID de producción: "
        )

        production = self.production_repository.get_by_id(
            production_id
        )

        if production is None:
            print("\nProducción no encontrada.")
            return

        print("\n" + "=" * 50)
        print(f"Producción #{production.id}")
        print("=" * 50)

        print(f"Receta: {production.recipe_name}")
        print(f"Cantidad fabricada: {production.quantity}")
        print(f"Costo total: ${production.total_cost:.0f}")
        print(f"Venta total: ${production.total_income:.0f}")
        print(f"Ganancia total: ${production.total_profit:.0f}")

        print("\nInsumos utilizados:")

        for supply in production.supplies_used:

            print(f"\n{supply['supply_name']}")

            print(
                f"Cantidad: {supply['quantity']:g} {supply['unit']}"
            )

            print(
                f"Costo unidad: ${supply['unit_price']:.2f}"
            )

        print("=" * 50)


    def show_production_summary(self, production):

        print("\n" + "=" * 50)
        print("RESUMEN PRODUCCIÓN")
        print("=" * 50)

        print(f"Receta: {production.recipe_name}")
        print(f"Cantidad: {production.quantity}")
        print(f"Costo unitario: ${production.unit_cost:.0f}")
        print(f"Costo total: ${production.total_cost:.0f}")
        print(f"Venta total: ${production.total_income:.0f}")
        print(f"Ganancia total: ${production.total_profit:.0f}")

        print("\nInsumos utilizados:")

        for supply in production.supplies_used:

            print(
                f"- {supply['supply_name']}: "
                f"{supply['quantity']:g} {supply['unit']}"
            )

        print("=" * 50)