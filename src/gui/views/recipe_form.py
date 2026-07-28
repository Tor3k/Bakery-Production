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
    QMessageBox
)

from controllers.recipe_gui_controller import RecipeGUIController
from models.recipe_supply import RecipeSupply


class RecipeForm(QDialog):

    def __init__(
        self,
        parent=None
    ):

        super().__init__(parent)

        self.controller = RecipeGUIController()

        self.supplies = []

        self.setWindowTitle(
            "Nueva receta"
        )


        self.setFixedWidth(
            500
        )


        self.build_ui()

        self.load_supplies()



    def build_ui(self):

        layout = QVBoxLayout(
            self
        )


        self.name_input = QLineEdit()

        self.name_input.setPlaceholderText(
            "Nombre de la receta"
        )


        self.yield_input = QLineEdit()

        self.yield_input.setPlaceholderText(
            "Cantidad de unidades que entrega"
        )


        self.price_input = QLineEdit()

        self.price_input.setPlaceholderText(
            "Precio de venta unitario"
        )



        self.supply_combo = QComboBox()


        self.quantity_input = QLineEdit()

        self.quantity_input.setPlaceholderText(
            "Cantidad utilizada"
        )



        add_layout = QHBoxLayout()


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



        buttons_layout = QHBoxLayout()


        self.cancel_button = QPushButton(
            "Cancelar"
        )


        self.save_button = QPushButton(
            "Guardar"
        )



        buttons_layout.addWidget(
            self.cancel_button
        )


        buttons_layout.addWidget(
            self.save_button
        )



        self.add_button.clicked.connect(
            self.add_supply
        )


        self.cancel_button.clicked.connect(
            self.close
        )


        self.save_button.clicked.connect(
            self.save_recipe
        )



        layout.addWidget(
            QLabel("Nombre")
        )

        layout.addWidget(
            self.name_input
        )



        layout.addWidget(
            QLabel("Agregar insumos")
        )

        layout.addLayout(
            add_layout
        )


        layout.addWidget(
            self.table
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



        layout.addLayout(
            buttons_layout
        )



    def load_supplies(self):

        supplies = self.controller.get_supplies()


        for supply in supplies:

            self.supply_combo.addItem(
                supply.name,
                supply.id
            )



    def add_supply(self):

        if self.supply_combo.currentData() is None:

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
                "La cantidad debe ser mayor a cero."
            )


            return



        supply_id = self.supply_combo.currentData()



        supply = self.controller.supply_repository.get_by_id(
            supply_id
        )



        self.supplies.append(
            RecipeSupply(
                supply_id,
                quantity
            )
        )



        row = self.table.rowCount()


        self.table.insertRow(
            row
        )



        self.table.setItem(
            row,
            0,
            QTableWidgetItem(
                supply.name
            )
        )



        self.table.setItem(
            row,
            1,
            QTableWidgetItem(
                str(quantity)
            )
        )



        self.table.setItem(
            row,
            2,
            QTableWidgetItem(
                supply.get_unit_name()
            )
        )



        self.quantity_input.clear()



    def save_recipe(self):

        name = self.name_input.text().strip()



        if not name:


            QMessageBox.warning(
                self,
                "Error",
                "Debe ingresar un nombre."
            )


            return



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



        if yield_quantity <= 0:


            QMessageBox.warning(
                self,
                "Error",
                "El rendimiento debe ser mayor a cero."
            )


            return



        if unit_sale_price <= 0:


            QMessageBox.warning(
                self,
                "Error",
                "El precio debe ser mayor a cero."
            )


            return



        if not self.supplies:


            QMessageBox.warning(
                self,
                "Error",
                "Debe agregar al menos un insumo."
            )


            return



        self.controller.create_recipe(
            name,
            yield_quantity,
            unit_sale_price,
            self.supplies
        )



        QMessageBox.information(
            self,
            "Éxito",
            "Receta creada correctamente."
        )


        self.accept()