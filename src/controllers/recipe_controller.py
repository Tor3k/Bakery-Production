from models.recipe import Recipe
from repositories.recipe_repository import RecipeRepository
from repositories.supply_repository import SupplyRepository
from services.recipe_service import RecipeService
from utils.input_validator import (
    get_positive_float,
    get_positive_integer,
    get_non_negative_integer
)


class RecipeController:

    def __init__(self):

        self.recipe_repository = RecipeRepository()
        self.supply_repository = SupplyRepository()
        self.recipe_service = RecipeService()


    def add_recipe(self):

        print("\n=== Agregar receta ===")

        name = input("Nombre de la receta: ")

        sale_price = get_positive_float(
            "Precio de venta: "
        )

        recipe = Recipe(
            name,
            sale_price
        )

        while True:

            self.show_supplies()

            supply_id = get_non_negative_integer(
                "\nID del insumo (0 para terminar): "
            )

            if supply_id == 0:
                break

            supply = self.supply_repository.get_by_id(
                supply_id
            )

            if supply is None:
                print("\nInsumo no encontrado.")
                continue

            quantity = get_positive_float(
                f"Cantidad de {supply.get_unit_name()}: "
            )

            recipe.add_supply(
                supply_id,
                quantity
            )

        self.recipe_repository.create(
            recipe
        )

        print("\nReceta creada correctamente.")


    def edit_recipe(self):

        self.show_recipes()

        recipe_id = get_positive_integer(
            "\nID de la receta a editar: "
        )

        recipe_data = self.recipe_repository.get_by_id(
            recipe_id
        )

        if recipe_data is None:
            print("\nReceta no encontrada.")
            return

        name = input(
            f"Nombre ({recipe_data[1]}): "
        )

        if name == "":
            name = recipe_data[1]

        price_input = input(
            f"Precio venta (${recipe_data[2]:.0f}): "
        )

        sale_price = (
            recipe_data[2]
            if price_input == ""
            else float(price_input)
        )

        recipe = Recipe(
            name,
            sale_price
        )

        self.recipe_repository.update(
            recipe_id,
            recipe
        )

        while True:

            print("\n=== Insumos ===")
            print("1. Ver insumos")
            print("2. Agregar insumo")
            print("3. Cambiar cantidad")
            print("4. Eliminar insumo")
            print("0. Terminar")

            option = input(
                "\nSeleccione opción: "
            )

            if option == "1":
                self.show_recipe_supplies(
                    recipe_id
                )

            elif option == "2":
                self.add_recipe_supply(
                    recipe_id
                )

            elif option == "3":
                self.update_recipe_supply(
                    recipe_id
                )

            elif option == "4":
                self.remove_recipe_supply(
                    recipe_id
                )

            elif option == "0":
                break

            else:
                print("\nOpción inválida.")

        print("\nReceta actualizada correctamente.")


    def show_recipe_supplies(
        self,
        recipe_id
    ):

        supplies = self.recipe_repository.get_recipe_detail(
            recipe_id
        )

        if not supplies:
            print("\nNo hay insumos.")
            return

        print("\n=== Insumos actuales ===")

        for supply in supplies:

            print(
                f"{supply[0]}. {supply[1]} - "
                f"{supply[6]:g} {supply[4]}"
            )


    def add_recipe_supply(
        self,
        recipe_id
    ):

        self.show_supplies()

        supply_id = get_positive_integer(
            "\nID insumo: "
        )

        supply = self.supply_repository.get_by_id(
            supply_id
        )

        if supply is None:
            print("\nInsumo no encontrado.")
            return

        quantity = get_positive_float(
            f"Cantidad de {supply.get_unit_name()}: "
        )

        self.recipe_repository.add_supply(
            recipe_id,
            supply_id,
            quantity
        )

        print("\nInsumo agregado.")


    def update_recipe_supply(
        self,
        recipe_id
    ):

        self.show_recipe_supplies(
            recipe_id
        )

        supply_id = get_positive_integer(
            "\nID insumo: "
        )

        quantity = get_positive_float(
            "\nNueva cantidad: "
        )

        self.recipe_repository.update_supply_quantity(
            recipe_id,
            supply_id,
            quantity
        )

        print("\nCantidad actualizada.")


    def remove_recipe_supply(
        self,
        recipe_id
    ):

        self.show_recipe_supplies(
            recipe_id
        )

        supply_id = get_positive_integer(
            "\nID insumo a eliminar: "
        )

        self.recipe_repository.remove_supply(
            recipe_id,
            supply_id
        )

        print("\nInsumo eliminado.")


    def show_supplies(self):

        supplies = self.supply_repository.get_all()

        if not supplies:
            print("\nNo hay insumos registrados.")
            return

        print("\n=== Insumos disponibles ===")

        for supply in supplies:

            print(
                f"{supply.id}. {supply.name} "
                f"- {supply.presentation_format}"
            )


    def show_recipes(self):

        recipes = self.recipe_repository.get_all()

        if not recipes:
            print("\nNo hay recetas registradas.")
            return

        print("\n=== Recetas ===")

        for recipe in recipes:

            print(
                f"{recipe[0]}. {recipe[1]} "
                f"- ${recipe[2]:.0f}"
            )


    def calculate_recipe(self):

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

        supply_data = self.recipe_repository.get_supplies(
            recipe_id
        )

        supplies = {}

        recipe = Recipe(
            recipe_data[1],
            recipe_data[2]
        )

        for supply_id, quantity in supply_data:

            supply = self.supply_repository.get_by_id(
                supply_id
            )

            if supply:
                supplies[supply_id] = supply

            recipe.add_supply(
                supply_id,
                quantity
            )

        cost = self.recipe_service.calculate_recipe_cost(
            recipe,
            supplies
        )

        profit = self.recipe_service.calculate_profit(
            cost,
            recipe.sale_price
        )

        print("\n=== Resultado ===")
        print(f"Receta: {recipe.name}")
        print(f"Costo producción: ${cost:.0f}")
        print(f"Precio venta: ${recipe.sale_price:.0f}")
        print(f"Ganancia: ${profit:.0f}")


    def show_recipe_detail(self):

        self.show_recipes()

        recipe_id = get_positive_integer(
            "\nID de la receta: "
        )

        recipe = self.recipe_repository.get_by_id(
            recipe_id
        )

        if recipe is None:
            print("\nReceta no encontrada.")
            return

        supplies = self.recipe_repository.get_recipe_detail(
            recipe_id
        )

        print("\n" + "=" * 50)
        print(f"Receta: {recipe[1]}")
        print("=" * 50)

        total_cost = 0

        for supply in supplies:

            (
                supply_id,
                name,
                brand,
                presentation_quantity,
                unit,
                price,
                quantity
            ) = supply

            unit_price = price / presentation_quantity
            cost = unit_price * quantity

            total_cost += cost

            print(f"\n{name}")

            if brand:
                print(f"Marca: {brand}")

            if unit == "unit":

                print(
                    f"Cantidad: {quantity:g} unidades"
                )

            else:

                print(
                    f"Cantidad: {quantity:g} {unit}"
                )

            print(
                f"Costo: ${cost:.0f}"
            )

        print("\n" + "-" * 50)
        print(f"Costo producción: ${total_cost:.0f}")
        print(f"Precio venta: ${recipe[2]:.0f}")
        print(f"Ganancia: ${recipe[2] - total_cost:.0f}")
        print("-" * 50)