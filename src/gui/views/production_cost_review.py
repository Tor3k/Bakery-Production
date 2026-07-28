from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QLineEdit,
    QMessageBox
)

from controllers.production_controller import ProductionController
from controllers.supply_gui_controller import SupplyGUIController


class ProductionCostReview(QDialog):

    def __init__(
        self,
        recipe_id,
        parent=None
    ):

        super().__init__(parent)

        self.recipe_id = recipe_id

        self.production_controller = ProductionController()

        self.supply_controller = SupplyGUIController()

        self.supplies = []


        self.setWindowTitle(
            "Revisar precio de insumos"
        )


        self.resize(
            850,
            600
        )


        self.build_ui()

        self.load_supplies()



    def build_ui(self):

        layout = QVBoxLayout(
            self
        )


        title = QLabel(
            "Revisar precio de insumos"
        )

        title.setObjectName(
            "pageTitle"
        )


        description = QLabel(
            "Actualiza los precios de compra utilizados para calcular los costos."
        )


        self.table = QTableWidget()


        self.table.setColumnCount(
            6
        )


        self.table.setHorizontalHeaderLabels(
            [
                "Insumo",
                "Cantidad receta",
                "Unidad",
                "Precio actual",
                "Costo aporte",
                "Nuevo precio"
            ]
        )



        self.summary_label = QLabel()

        self.summary_label.setWordWrap(
            True
        )



        buttons_layout = QHBoxLayout()


        self.cancel_button = QPushButton(
            "Cancelar"
        )


        self.save_button = QPushButton(
            "Guardar cambios"
        )


        buttons_layout.addWidget(
            self.cancel_button
        )


        buttons_layout.addWidget(
            self.save_button
        )


        buttons_layout.addStretch()



        self.cancel_button.clicked.connect(
            self.close
        )


        self.save_button.clicked.connect(
            self.save_changes
        )



        layout.addWidget(
            title
        )


        layout.addWidget(
            description
        )


        layout.addWidget(
            self.table
        )


        layout.addWidget(
            self.summary_label
        )


        layout.addLayout(
            buttons_layout
        )



    def load_supplies(self):

        recipe_supplies = self.production_controller.recipe_repository.get_recipe_detail(
            self.recipe_id
        )


        self.supplies = []


        self.table.setRowCount(
            len(recipe_supplies)
        )



        for row, data in enumerate(recipe_supplies):

            (
                supply_id,
                name,
                brand,
                presentation_quantity,
                unit,
                price,
                quantity
            ) = data



            supply = self.supply_controller.get_supply_by_id(
                supply_id
            )


            if supply:

                self.supplies.append(
                    supply
                )



            unit_cost = (
                price /
                presentation_quantity
            )


            cost = (
                unit_cost *
                quantity
            )



            values = [
                name,
                str(quantity),
                unit,
                f"${price:.0f}",
                f"${cost:.0f}"
            ]



            for column, value in enumerate(values):

                self.table.setItem(
                    row,
                    column,
                    QTableWidgetItem(
                        value
                    )
                )



            price_input = QLineEdit()


            price_input.setText(
                str(price)
            )


            price_input.editingFinished.connect(
                self.update_costs
            )



            self.table.setCellWidget(
                row,
                5,
                price_input
            )



        self.table.resizeColumnsToContents()


        self.update_summary()



    def update_costs(self):

        supplies = self.production_controller.recipe_repository.get_recipe_detail(
            self.recipe_id
        )


        for row, supply in enumerate(supplies):

            (
                supply_id,
                name,
                brand,
                presentation_quantity,
                unit,
                price,
                quantity
            ) = supply



            price_widget = self.table.cellWidget(
                row,
                5
            )


            if price_widget is None:

                continue



            try:

                new_price = float(
                    price_widget.text()
                )


            except ValueError:

                continue



            if presentation_quantity <= 0:

                continue



            unit_cost = (
                new_price /
                presentation_quantity
            )


            cost = (
                unit_cost *
                quantity
            )



            self.table.setItem(
                row,
                3,
                QTableWidgetItem(
                    f"${new_price:.0f}"
                )
            )


            self.table.setItem(
                row,
                4,
                QTableWidgetItem(
                    f"${cost:.0f}"
                )
            )



        self.update_summary()



    def update_summary(self):

        recipe = self.production_controller.recipe_repository.get_by_id(
            self.recipe_id
        )


        if recipe is None:

            return



        total_cost = 0



        supplies = self.production_controller.recipe_repository.get_recipe_detail(
            self.recipe_id
        )



        for row, supply in enumerate(supplies):

            (
                supply_id,
                name,
                brand,
                presentation_quantity,
                unit,
                price,
                quantity
            ) = supply



            price_widget = self.table.cellWidget(
                row,
                5
            )


            if price_widget:

                try:

                    price = float(
                        price_widget.text()
                    )


                except ValueError:

                    continue



            if presentation_quantity <= 0:

                continue



            unit_cost = (
                price /
                presentation_quantity
            )



            total_cost += (
                unit_cost *
                quantity
            )



        yield_quantity = recipe[2]


        if yield_quantity > 0:

            unit_cost = (
                total_cost /
                yield_quantity
            )

        else:

            unit_cost = 0



        self.summary_label.setText(
            f"""
Costo receta: ${total_cost:.0f}

Rendimiento: {yield_quantity} unidades

Costo unitario: ${unit_cost:.0f}
"""
        )



    def save_changes(self):

        for row, supply in enumerate(self.supplies):

            widget = self.table.cellWidget(
                row,
                5
            )


            if widget is None:

                continue



            try:

                new_price = float(
                    widget.text()
                )


            except ValueError:

                QMessageBox.warning(
                    self,
                    "Error",
                    "Existe un precio inválido."
                )

                return



            if new_price <= 0:

                QMessageBox.warning(
                    self,
                    "Error",
                    "Los precios deben ser mayores a cero."
                )

                return



            supply.price = new_price


            self.supply_controller.update_supply(
                supply
            )



        QMessageBox.information(
            self,
            "Éxito",
            "Precios de insumos actualizados."
        )


        self.accept()