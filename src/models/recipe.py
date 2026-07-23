class Recipe:

    def __init__(
        self,
        name,
        sale_price
    ):

        self.id = None
        self.name = name
        self.sale_price = sale_price
        self.supplies = []


    def add_supply(
        self,
        supply_id,
        quantity
    ):

        self.supplies.append(
            (
                supply_id,
                quantity
            )
        )


    def update_supply(
        self,
        supply_id,
        quantity
    ):

        for index, (current_supply_id, _) in enumerate(self.supplies):

            if current_supply_id == supply_id:

                self.supplies[index] = (
                    supply_id,
                    quantity
                )

                return True

        return False


    def remove_supply(
        self,
        supply_id
    ):

        for index, (current_supply_id, _) in enumerate(self.supplies):

            if current_supply_id == supply_id:

                del self.supplies[index]

                return True

        return False


    def has_supply(
        self,
        supply_id
    ):

        for current_supply_id, _ in self.supplies:

            if current_supply_id == supply_id:

                return True

        return False