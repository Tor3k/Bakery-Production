from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QComboBox,
    QLineEdit,
    QMessageBox
)

from controllers.production_controller import ProductionController
from gui.views.production_cost_review import ProductionCostReview


class ProductionForm(QDialog):

    def __init__(
        self,
        parent=None
    ):

        super().__init__(parent)

        self.controller = ProductionController()

        self.production = None


        self.setWindowTitle(
            "Nueva producción"
        )


        self.resize(
            500,
            600
        )


        self.build_ui()

        self.load_recipes()



    def build_ui(self):

        layout = QVBoxLayout(
            self
        )


        layout.addWidget(
            QLabel("Receta")
        )


        self.recipe_combo = QComboBox()


        layout.addWidget(
            self.recipe_combo
        )



        self.review_cost_button = QPushButton(
            "🔍 Revisar precio de insumos"
        )


        layout.addWidget(
            self.review_cost_button
        )



        layout.addWidget(
            QLabel("Cantidad a producir")
        )


        self.quantity_input = QLineEdit()


        self.quantity_input.setPlaceholderText(
            "Cantidad de unidades"
        )


        layout.addWidget(
            self.quantity_input
        )



        layout.addWidget(
            QLabel("Precio venta unitario")
        )


        self.sale_price_input = QLineEdit()


        self.sale_price_input.setPlaceholderText(
            "Dejar vacío para usar precio receta"
        )


        layout.addWidget(
            self.sale_price_input
        )



        self.calculate_button = QPushButton(
            "Calcular producción"
        )


        layout.addWidget(
            self.calculate_button
        )



        self.summary_label = QLabel()


        self.summary_label.setWordWrap(
            True
        )


        layout.addWidget(
            self.summary_label
        )



        buttons_layout = QHBoxLayout()


        self.cancel_button = QPushButton(
            "Cancelar"
        )


        self.save_button = QPushButton(
            "Guardar producción"
        )



        buttons_layout.addWidget(
            self.cancel_button
        )


        buttons_layout.addWidget(
            self.save_button
        )


        layout.addLayout(
            buttons_layout
        )



        self.review_cost_button.clicked.connect(
            self.open_cost_review
        )


        self.calculate_button.clicked.connect(
            self.calculate_production
        )


        self.cancel_button.clicked.connect(
            self.close
        )


        self.save_button.clicked.connect(
            self.save_production
        )



    def load_recipes(self):

        recipes = self.controller.get_recipes()


        for recipe in recipes:

            self.recipe_combo.addItem(
                recipe[1],
                recipe[0]
            )



    def open_cost_review(self):

        recipe_id = self.recipe_combo.currentData()


        if recipe_id is None:

            return



        review = ProductionCostReview(
            recipe_id,
            self
        )


        if review.exec():

            self.production = None

            self.summary_label.clear()



    def calculate_production(self):

        recipe_id = self.recipe_combo.currentData()


        if recipe_id is None:

            return



        try:

            quantity = int(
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



        sale_price = None


        if self.sale_price_input.text().strip():


            try:

                sale_price = float(
                    self.sale_price_input.text()
                )


            except ValueError:

                QMessageBox.warning(
                    self,
                    "Error",
                    "Precio de venta inválido."
                )

                return



            if sale_price <= 0:

                QMessageBox.warning(
                    self,
                    "Error",
                    "El precio debe ser mayor a cero."
                )

                return



        production = self.controller.create_production(
            recipe_id,
            quantity,
            sale_price
        )



        if production is None:


            QMessageBox.warning(
                self,
                "Error",
                "No se pudo calcular la producción."
            )


            return



        self.production = production



        recipe = self.controller.get_recipe_by_id(
            recipe_id
        )



        text = ""


        text += (
            f"Receta: {production.recipe_name}\n\n"
        )


        if recipe:

            text += (
                f"Rendimiento receta: {recipe[2]} unidades\n"
            )


        text += (
            f"Precio venta utilizado: ${production.unit_sale_price:.0f}\n\n"
        )



        text += (
            f"Cantidad producida: {production.quantity}\n\n"
        )


        text += (
            f"Costo unitario: ${production.unit_cost:.0f}\n"
        )


        text += (
            f"Ganancia por unidad: ${production.unit_profit:.0f}\n\n"
        )


        text += (
            f"Costo total: ${production.total_cost:.0f}\n"
        )


        text += (
            f"Ingreso total: ${production.total_income:.0f}\n"
        )


        text += (
            f"Ganancia total: ${production.total_profit:.0f}\n"
        )


        text += (
            f"Margen: {production.profit_margin:.1f}%"
        )



        self.summary_label.setText(
            text
        )



    def save_production(self):

        if self.production is None:


            QMessageBox.warning(
                self,
                "Error",
                "Primero debe calcular la producción."
            )


            return



        self.controller.save_production(
            self.production
        )



        msg = QMessageBox(
            self
        )


        msg.setWindowTitle(
            "Éxito"
        )


        msg.setText(
            "Producción registrada correctamente."
        )


        msg.setIcon(
            QMessageBox.NoIcon
        )


        msg.exec()



        self.accept()