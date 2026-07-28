from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QMessageBox
)

from controllers.supply_gui_controller import SupplyGUIController


class SupplyForm(QDialog):

    def __init__(
        self,
        parent=None,
        supply=None
    ):

        super().__init__(parent)

        self.controller = SupplyGUIController()

        self.supply = supply


        if self.supply:

            self.setWindowTitle(
                "Editar insumo"
            )

        else:

            self.setWindowTitle(
                "Nuevo insumo"
            )


        self.setFixedWidth(
            420
        )


        self.build_ui()


        if self.supply:

            self.load_supply()



    def build_ui(self):

        layout = QVBoxLayout(
            self
        )


        self.name_input = QLineEdit()

        self.name_input.setPlaceholderText(
            "Nombre"
        )


        self.brand_input = QLineEdit()

        self.brand_input.setPlaceholderText(
            "Marca (opcional)"
        )


        self.format_combo = QComboBox()


        self.format_combo.addItem(
            "Kilogramos",
            ("g", 1000, "kg")
        )


        self.format_combo.addItem(
            "Gramos",
            ("g", 1, "g")
        )


        self.format_combo.addItem(
            "Litros",
            ("ml", 1000, "L")
        )


        self.format_combo.addItem(
            "Mililitros",
            ("ml", 1, "ml")
        )


        self.format_combo.addItem(
            "Unidad",
            ("unit", 1, "unidad")
        )



        self.quantity_input = QLineEdit()

        self.quantity_input.setPlaceholderText(
            "Cantidad del formato"
        )



        self.price_input = QLineEdit()

        self.price_input.setPlaceholderText(
            "Precio compra"
        )



        buttons_layout = QHBoxLayout()


        self.cancel_button = QPushButton(
            "Cancelar"
        )


        self.save_button = QPushButton(
            "Guardar"
        )


        buttons_layout.addWidget(
            self.save_button
        )


        buttons_layout.addWidget(
            self.cancel_button
        )



        self.cancel_button.clicked.connect(
            self.close
        )


        self.save_button.clicked.connect(
            self.save_supply
        )



        layout.addWidget(
            QLabel("Nombre")
        )


        layout.addWidget(
            self.name_input
        )



        layout.addWidget(
            QLabel("Marca")
        )


        layout.addWidget(
            self.brand_input
        )



        layout.addWidget(
            QLabel("Formato")
        )


        layout.addWidget(
            self.format_combo
        )



        layout.addWidget(
            QLabel("Cantidad del formato")
        )


        layout.addWidget(
            self.quantity_input
        )



        layout.addWidget(
            QLabel("Precio compra")
        )


        layout.addWidget(
            self.price_input
        )


        layout.addLayout(
            buttons_layout
        )



    def load_supply(self):

        self.name_input.setText(
            self.supply.name
        )


        self.brand_input.setText(
            self.supply.brand or ""
        )


        self.price_input.setText(
            str(self.supply.price)
        )



        multiplier = 1


        for index in range(
            self.format_combo.count()
        ):


            unit, combo_multiplier, format_unit = self.format_combo.itemData(
                index
            )


            if unit == self.supply.unit:


                self.format_combo.setCurrentIndex(
                    index
                )


                multiplier = combo_multiplier


                break



        quantity = (
            self.supply.presentation_quantity /
            multiplier
        )


        self.quantity_input.setText(
            str(quantity)
        )



    def save_supply(self):

        name = self.name_input.text().strip()


        brand = self.brand_input.text().strip()



        if not name:

            QMessageBox.warning(
                self,
                "Error",
                "El nombre es obligatorio."
            )

            return



        try:

            quantity = float(
                self.quantity_input.text()
            )


            price = float(
                self.price_input.text()
            )


        except ValueError:

            QMessageBox.warning(
                self,
                "Error",
                "Cantidad y precio deben ser números."
            )

            return



        if quantity <= 0 or price <= 0:

            QMessageBox.warning(
                self,
                "Error",
                "Los valores deben ser mayores a cero."
            )

            return



        unit, multiplier, format_unit = self.format_combo.currentData()



        presentation_quantity = (
            quantity * multiplier
        )



        if format_unit == "unidad":


            if quantity == 1:

                presentation_format = "1 unidad"

            else:

                presentation_format = (
                    f"{quantity:g} unidades"
                )


        else:

            presentation_format = (
                f"{quantity:g} {format_unit}"
            )



        if self.supply:


            self.supply.name = name

            self.supply.brand = brand

            self.supply.presentation_quantity = presentation_quantity

            self.supply.unit = unit

            self.supply.price = price

            self.supply.presentation_format = presentation_format



            self.controller.update_supply(
                self.supply
            )


            msg = QMessageBox(
                self
            )

            msg.setWindowTitle(
                "Éxito"
            )

            msg.setText(
                "Insumo actualizado correctamente.\n\n"
                "El nuevo costo será usado en los próximos cálculos de recetas."
            )

            msg.setIcon(
                QMessageBox.NoIcon
            )

            msg.exec()



        else:


            self.controller.create_supply(
                name,
                brand,
                presentation_quantity,
                unit,
                price,
                presentation_format
            )


            msg = QMessageBox(
                self
            )

            msg.setWindowTitle(
                "Éxito"
            )

            msg.setText(
                "Insumo agregado correctamente."
            )

            msg.setIcon(
                QMessageBox.NoIcon
            )

            msg.exec()



        self.accept()