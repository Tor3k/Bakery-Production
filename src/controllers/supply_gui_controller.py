from models.supply import Supply
from repositories.supply_repository import SupplyRepository


class SupplyGUIController:

    def __init__(self):

        self.repository = SupplyRepository()


    def get_supplies(self):

        return self.repository.get_all()


    def get_supply_by_id(
        self,
        supply_id
    ):

        return self.repository.get_by_id(
            supply_id
        )


    def create_supply(
        self,
        name,
        brand,
        presentation_quantity,
        unit,
        price,
        presentation_format
    ):

        supply = Supply(
            name,
            brand,
            presentation_quantity,
            unit,
            price,
            presentation_format
        )

        self.repository.create(
            supply
        )


    def update_supply(
        self,
        supply
    ):

        self.repository.update(
            supply
        )