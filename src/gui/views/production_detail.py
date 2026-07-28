from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QPushButton
)

from controllers.production_controller import ProductionController


class ProductionDetail(QDialog):

    def __init__(
        self,
        production_id,
        parent=None
    ):

        super().__init__(parent)

        self.controller = ProductionController()

        self.production_id = production_id


        self.setWindowTitle(
            "Detalle de producción"
        )


        self.resize(
            500,
            600
        )


        self.build_ui()

        self.load_detail()



    def build_ui(self):

        layout = QVBoxLayout(
            self
        )


        self.detail_label = QLabel()


        self.detail_label.setWordWrap(
            True
        )


        self.close_button = QPushButton(
            "Cerrar"
        )


        self.close_button.clicked.connect(
            self.close
        )


        layout.addWidget(
            self.detail_label
        )


        layout.addWidget(
            self.close_button
        )



    def load_detail(self):

        production = self.controller.get_production_by_id(
            self.production_id
        )


        if production is None:

            return



        text = ""


        text += (
            f"Producción #{production.id}\n\n"
        )


        text += (
            f"Receta: {production.recipe_name}\n"
        )


        text += (
            f"Fecha: "
            f"{production.production_date.strftime('%d/%m/%Y %H:%M')}\n\n"
        )


        text += (
            f"Cantidad producida: "
            f"{production.quantity}\n\n"
        )



        text += (
            "RESUMEN ECONÓMICO\n"
        )


        text += (
            "--------------------\n"
        )


        text += (
            f"Precio venta unidad: "
            f"${production.unit_sale_price:.0f}\n"
        )


        text += (
            f"Costo unidad: "
            f"${production.unit_cost:.0f}\n"
        )


        text += (
            f"Ganancia unidad: "
            f"${production.unit_profit:.0f}\n\n"
        )


        text += (
            f"Costo producción: "
            f"${production.total_cost:.0f}\n"
        )


        text += (
            f"Ingreso total: "
            f"${production.total_income:.0f}\n"
        )


        text += (
            f"Ganancia total: "
            f"${production.total_profit:.0f}\n"
        )


        text += (
            f"Margen: "
            f"{production.profit_margin:.1f}%\n\n"
        )



        text += (
            "INSUMOS UTILIZADOS\n"
        )


        text += (
            "--------------------\n"
        )



        for supply in production.supplies_used:


            text += (
                f"\n{supply['supply_name']}\n"
            )


            text += (
                f"Cantidad: "
                f"{supply['quantity']:g} "
                f"{supply['unit']}\n"
            )


            text += (
                f"Costo unidad: "
                f"${supply['unit_price']:.2f}\n"
            )


            text += (
                f"Costo total: "
                f"${supply['total_cost']:.0f}\n"
            )



        self.detail_label.setText(
            text
        )