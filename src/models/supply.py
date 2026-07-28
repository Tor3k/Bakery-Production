class Supply:

    def __init__(
        self,
        name,
        brand,
        presentation_quantity,
        unit,
        price,
        presentation_format
    ):

        self.id = None

        self.name = name

        self.brand = brand

        self.presentation_quantity = presentation_quantity

        self.unit = unit

        self.price = price

        self.presentation_format = presentation_format


    def calculate_unit_price(self):

        return self.price / self.presentation_quantity


    def get_unit_name(self):

        if self.unit == "g":

            return "gramo"


        elif self.unit == "ml":

            return "mililitro"


        elif self.unit == "unit":

            return "unidad"


        return self.unit