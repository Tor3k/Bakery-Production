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
            return "g", 1000, "kg"

        elif option == "2":
            return "g", 1, "g"

        elif option == "3":
            return "ml", 1000, "L"

        elif option == "4":
            return "ml", 1, "ml"

        elif option == "5":
            return "unit", 1, "unidad"

        return None, None, None


    def add_supply(self):

        print("\n=== Agregar insumo ===")

        name = input("Nombre: ")
        brand = input("Marca (opcional): ")

        unit, multiplier, format_unit = self.select_format()

        if unit is None:
            print("\nFormato inválido.")
            return

        quantity = get_positive_float(
            "Cantidad del formato: "
        )

        presentation_quantity = quantity * multiplier

        if format_unit == "unidad":

            if quantity == 1:
                presentation_format = "1 unidad"
            else:
                presentation_format = f"{quantity:g} unidades"

        else:

            presentation_format = f"{quantity:g} {format_unit}"

        price = get_positive_float(
            "Precio del insumo: "
        )

        supply = Supply(
            name,
            brand,
            presentation_quantity,
            unit,
            price,
            presentation_format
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

            print(f"Formato: {supply.presentation_format}")

            print(f"Precio: ${supply.price:.0f}")

            cost = supply.calculate_unit_price()

            print(
                f"Costo por {supply.get_unit_name()}: ${cost:g}"
            )

            print("-" * 40)


    def edit_supply(self):

        self.show_supplies()

        supply_id = get_integer(
            "\nID del insumo: "
        )

        supply = self.repository.get_by_id(
            supply_id
        )

        if supply is None:
            print("\nInsumo no encontrado.")
            return

        print("\n=== Editar insumo ===")

        print(
            f"Formato actual: {supply.presentation_format}"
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