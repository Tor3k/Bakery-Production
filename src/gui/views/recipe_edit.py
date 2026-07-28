from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QInputDialog
)

from controllers.recipe_gui_controller import RecipeGUIController


class RecipeEdit(QDialog):

    def __init__(
        self,
        recipe_id,
        parent=None
    ):

        super().__init__(parent)

        self.controller = RecipeGUIController()

        self.recipe_id = recipe_id


        self.setWindowTitle(
            "Editar receta"
        )


        self.resize(
            800,
            650
        )


        self.setMinimumSize(
            650,
            500
        )


        self.build_ui()

        self.load_recipe()

        self.load_supplies()



    def build_ui(self):

        layout = QVBoxLayout(
            self
        )


        self.name_input = QLineEdit()

        self.yield_input = QLineEdit()

        self.price_input = QLineEdit()



        layout.addWidget(
            QLabel("Nombre")
        )

        layout.addWidget(
            self.name_input
        )



        layout.addWidget(
            QLabel("Agregar insumo")
        )


        add_layout = QHBoxLayout()


        self.supply_combo = QComboBox()


        self.quantity_input = QLineEdit()

        self.quantity_input.setPlaceholderText(
            "Cantidad"
        )


        self.add_button = QPushButton(
            "Agregar insumo"
        )



        add_layout.addWidget(
            self.supply_combo
        )


        add_layout.addWidget(
            self.quantity_input
        )


        add_layout.addWidget(
            self.add_button
        )


        layout.addLayout(
            add_layout
        )



        layout.addWidget(
            QLabel("Insumos actuales")
        )



        self.table = QTableWidget()


        self.table.setColumnCount(
            3
        )


        self.table.setHorizontalHeaderLabels(
            [
                "Insumo",
                "Cantidad",
                "Unidad"
            ]
        )


        self.table.horizontalHeader().setStretchLastSection(
            True
        )


        layout.addWidget(
            self.table
        )



        edit_layout = QHBoxLayout()


        self.update_button = QPushButton(
            "Editar cantidad insumo"
        )


        self.remove_button = QPushButton(
            "Eliminar insumo"
        )


        self.update_button.setMinimumWidth(
            170
        )


        self.remove_button.setMinimumWidth(
            170
        )



        edit_layout.addWidget(
            self.update_button
        )


        edit_layout.addWidget(
            self.remove_button
        )


        layout.addLayout(
            edit_layout
        )



        layout.addWidget(
            QLabel("Rendimiento de la receta")
        )


        layout.addWidget(
            self.yield_input
        )



        layout.addWidget(
            QLabel("Precio venta unitario")
        )


        layout.addWidget(
            self.price_input
        )



        save_layout = QHBoxLayout()


        self.save_button = QPushButton(
            "Guardar cambios"
        )


        save_layout.addStretch()


        save_layout.addWidget(
            self.save_button
        )


        save_layout.addStretch()


        layout.addLayout(
            save_layout
        )



        self.add_button.clicked.connect(
            self.add_supply
        )


        self.update_button.clicked.connect(
            self.update_supply
        )


        self.remove_button.clicked.connect(
            self.remove_supply
        )


        self.save_button.clicked.connect(
            self.save_changes
        )



    def load_recipe(self):

        recipe = self.controller.get_recipe_by_id(
            self.recipe_id
        )


        if recipe is None:

            return



        self.name_input.setText(
            recipe[1]
        )


        self.yield_input.setText(
            str(recipe[2])
        )


        self.price_input.setText(
            str(recipe[3])
        )


        self.load_recipe_supplies()



    def load_recipe_supplies(self):

        supplies = self.controller.get_recipe_supplies(
            self.recipe_id
        )


        self.table.setRowCount(
            len(supplies)
        )


        for row, supply in enumerate(supplies):


            self.table.setItem(
                row,
                0,
                QTableWidgetItem(
                    str(supply[1])
                )
            )


            self.table.setItem(
                row,
                1,
                QTableWidgetItem(
                    str(supply[6])
                )
            )


            self.table.setItem(
                row,
                2,
                QTableWidgetItem(
                    str(supply[4])
                )
            )



        self.table.resizeColumnsToContents()



    def load_supplies(self):

        supplies = self.controller.get_supplies()


        for supply in supplies:

            self.supply_combo.addItem(
                supply.name,
                supply.id
            )



    def add_supply(self):

        supply_id = self.supply_combo.currentData()


        if supply_id is None:

            return



        try:

            quantity = float(
                self.quantity_input.text()
            )


        except ValueError:


            QMessageBox.warning(
                self,
                "Error",
                "Cantidad inválida."
            )


            return



        if quantity <= 0:


            QMessageBox.warning(
                self,
                "Error",
                "Cantidad debe ser mayor a cero."
            )


            return



        self.controller.add_supply_to_recipe(
            self.recipe_id,
            supply_id,
            quantity
        )


        self.quantity_input.clear()


        self.load_recipe_supplies()



    def update_supply(self):

        row = self.table.currentRow()


        if row == -1:

            return



        supplies = self.controller.get_recipe_supplies(
            self.recipe_id
        )


        supply_id = supplies[row][0]



        quantity, ok = QInputDialog.getDouble(
            self,
            "Editar cantidad insumo",
            "Nueva cantidad:"
        )



        if not ok:

            return



        if quantity <= 0:

            return



        self.controller.update_supply_quantity(
            self.recipe_id,
            supply_id,
            quantity
        )


        self.load_recipe_supplies()



    def remove_supply(self):

        row = self.table.currentRow()


        if row == -1:

            return



        supplies = self.controller.get_recipe_supplies(
            self.recipe_id
        )


        supply_id = supplies[row][0]



        self.controller.remove_supply_from_recipe(
            self.recipe_id,
            supply_id
        )


        self.load_recipe_supplies()



    def save_changes(self):

        name = self.name_input.text().strip()



        try:

            yield_quantity = int(
                self.yield_input.text()
            )


            unit_sale_price = float(
                self.price_input.text()
            )



        except ValueError:


            QMessageBox.warning(
                self,
                "Error",
                "Rendimiento y precio inválidos."
            )


            return



        from models.recipe import Recipe



        recipe = Recipe(
            name,
            yield_quantity,
            unit_sale_price
        )



        self.controller.update_recipe(
            self.recipe_id,
            recipe
        )



        QMessageBox.information(
            self,
            "Éxito",
            "Receta actualizada."
        )


        self.accept()