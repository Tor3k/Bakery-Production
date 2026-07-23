from controllers.supply_controller import SupplyController
from controllers.recipe_controller import RecipeController
from controllers.production_controller import ProductionController


class Menu:

    def __init__(self):

        self.supply_controller = SupplyController()
        self.recipe_controller = RecipeController()
        self.production_controller = ProductionController()


    def show(self):

        while True:

            print("\n=== Bakery Production ===")
            print("1. Insumos")
            print("2. Recetas")
            print("3. Producción")
            print("4. Historial")
            print("0. Salir")

            option = input("\nSeleccione una opción: ")

            if option == "1":

                self.supplies_menu()

            elif option == "2":

                self.recipes_menu()

            elif option == "3":

                self.production_menu()

            elif option == "4":

                self.history_menu()

            elif option == "0":

                break

            else:

                print("\nOpción inválida.")


    def supplies_menu(self):

        while True:

            print("\n=== Insumos ===")
            print("1. Agregar insumo")
            print("2. Ver insumos")
            print("3. Editar insumo")
            print("0. Volver")

            option = input("\nSeleccione una opción: ")

            if option == "1":

                self.supply_controller.add_supply()

            elif option == "2":

                self.supply_controller.show_supplies()

            elif option == "3":

                self.supply_controller.edit_supply()

            elif option == "0":

                break

            else:

                print("\nOpción inválida.")


    def recipes_menu(self):

        while True:

            print("\n=== Recetas ===")
            print("1. Agregar receta")
            print("2. Ver recetas")
            print("3. Ver detalle de receta")
            print("4. Calcular receta")
            print("5. Editar receta")
            print("0. Volver")

            option = input("\nSeleccione una opción: ")

            if option == "1":

                self.recipe_controller.add_recipe()

            elif option == "2":

                self.recipe_controller.show_recipes()

            elif option == "3":

                self.recipe_controller.show_recipe_detail()

            elif option == "4":

                self.recipe_controller.calculate_recipe()

            elif option == "5":

                self.recipe_controller.edit_recipe()

            elif option == "0":

                break

            else:

                print("\nOpción inválida.")


    def production_menu(self):

        while True:

            print("\n=== Producción ===")
            print("1. Crear producción")
            print("0. Volver")

            option = input("\nSeleccione una opción: ")

            if option == "1":

                self.production_controller.create_production()

            elif option == "0":

                break

            else:

                print("\nOpción inválida.")


    def history_menu(self):

        while True:

            print("\n=== Historial ===")
            print("1. Ver historial")
            print("2. Ver detalle producción")
            print("0. Volver")

            option = input("\nSeleccione una opción: ")

            if option == "1":

                self.production_controller.show_history()

            elif option == "2":

                self.production_controller.show_production_detail()

            elif option == "0":

                break

            else:

                print("\nOpción inválida.")