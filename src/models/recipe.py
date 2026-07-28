from models.recipe_supply import RecipeSupply


class Recipe:

    def __init__(
        self,
        name,
        yield_quantity,
        unit_sale_price
    ):

        self.id = None

        self.name = name

        # Cantidad de unidades que entrega esta receta
        self.yield_quantity = yield_quantity

        # Precio de venta de cada unidad
        self.unit_sale_price = unit_sale_price

        self.supplies = []



    def add_supply(
        self,
        supply_id,
        quantity
    ):

        if self.has_supply(
            supply_id
        ):

            return False


        recipe_supply = RecipeSupply(
            supply_id,
            quantity
        )


        self.supplies.append(
            recipe_supply
        )


        return True



    def update_supply(
        self,
        supply_id,
        quantity
    ):

        for supply in self.supplies:


            if supply.supply_id == supply_id:


                supply.quantity = quantity


                return True


        return False



    def remove_supply(
        self,
        supply_id
    ):

        for index, supply in enumerate(
            self.supplies
        ):


            if supply.supply_id == supply_id:


                del self.supplies[index]


                return True


        return False



    def has_supply(
        self,
        supply_id
    ):

        for supply in self.supplies:


            if supply.supply_id == supply_id:

                return True


        return False



    def calculate_unit_cost(
        self,
        total_recipe_cost
    ):

        if self.yield_quantity <= 0:

            return 0


        return (
            total_recipe_cost /
            self.yield_quantity
        )