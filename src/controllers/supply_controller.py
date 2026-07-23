from models.supply import Supply
from repositories.supply_repository import SupplyRepository
from utils.input_validator import (
    get_positive_float,
    get_integer
)


class SupplyController:

    def __init__(self):
        self.repository = SupplyRepository()


    def select_format(self):

        print("\nFormato de compra")
        print("1. Kilogramos")
        print("2. Gramos")
        print("3. Litros")
        print("4. Mililitros")
        print("5. Unidad")

        option = input("\nSeleccione una opción: ")

        if option == "1":
            return "g", 1000

        elif option == "2":
            return "g", 1

        elif option == "3":
            return "ml", 1000

        elif option == "4":
            return "ml", 1

        elif option == "5":
            return "unit", 1

        return None, None


    def format_quantity(self, quantity, unit):

        if unit == "g":

            if quantity >= 1000:
                return f"{quantity / 1000:g} kg"

            return f"{quantity:g} g"

        elif unit == "ml":

            if quantity >= 1000:
                return f"{quantity / 1000:g} L"

            return f"{quantity:g} ml"

        elif unit == "unit":

            if quantity == 1:
                return "1 unidad"

            return f"{quantity:g} unidades"

        return f"{quantity:g} {unit}"


    def add_supply(self):

        print("\n=== Agregar insumo ===")

        name = input("Nombre: ")
        brand = input("Marca (opcional): ")

        unit, multiplier = self.select_format()

        if unit is None:
            print("\nFormato inválido.")
            return

        quantity = get_positive_float(
            "Cantidad del formato: "
        )

        presentation_quantity = quantity * multiplier

        price = get_positive_float(
            "Precio del insumo: "
        )

        supply = Supply(
            name,
            brand,
            presentation_quantity,
            unit,
            price
        )

        self.repository.create(supply)

        print("\nInsumo agregado correctamente.")


    def show_supplies(self):

        supplies = self.repository.get_all()

        if not supplies:
            print("\nNo hay insumos registrados.")
            return

        for supply in supplies:

            print("\n" + "-" * 40)

            print(f"ID: {supply.id}")
            print(f"Nombre: {supply.name}")

            if supply.brand:
                print(f"Marca: {supply.brand}")

            print(
                f"Formato: {self.format_quantity(supply.presentation_quantity, supply.unit)}"
            )

            print(
                f"Precio: ${supply.price:.0f}"
            )

            print(
                f"Costo por {supply.get_unit_name()}: ${supply.calculate_unit_price():.4f}"
            )

            print("-" * 40)


    def edit_supply(self):

        self.show_supplies()

        supply_id = get_integer(
            "\nID del insumo: "
        )

        supply = self.repository.get_by_id(supply_id)

        if supply is None:
            print("\nInsumo no encontrado.")
            return

        print("\n=== Editar insumo ===")

        print(
            f"Formato actual: {self.format_quantity(supply.presentation_quantity, supply.unit)}"
        )

        name = input(
            f"Nombre ({supply.name}) [Enter mantiene]: "
        )

        if name:
            supply.name = name

        brand = input(
            f"Marca ({supply.brand}) [Enter mantiene]: "
        )

        if brand:
            supply.brand = brand

        price_input = input(
            f"Precio (${supply.price:.0f}) [Enter mantiene]: "
        )

        if price_input:
            supply.price = float(price_input)

        self.repository.update(supply)

        print("\nInsumo actualizado correctamente.")