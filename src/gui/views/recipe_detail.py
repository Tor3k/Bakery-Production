from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHBoxLayout
)

from controllers.recipe_gui_controller import RecipeGUIController


class RecipeDetail(QDialog):

    def __init__(
        self,
        recipe_id,
        parent=None
    ):

        super().__init__(parent)

        self.controller = RecipeGUIController()

        self.recipe_id = recipe_id


        self.setWindowTitle(
            "Detalle de receta"
        )


        self.resize(
            650,
            550
        )


        self.build_ui()

        self.load_detail()



    def build_ui(self):

        layout = QVBoxLayout(
            self
        )


        self.title_label = QLabel()


        self.title_label.setObjectName(
            "pageTitle"
        )



        self.table = QTableWidget()


        self.table.setColumnCount(
            4
        )


        self.table.setHorizontalHeaderLabels(
            [
                "Insumo",
                "Cantidad",
                "Unidad",
                "Costo"
            ]
        )



        self.summary_label = QLabel()


        self.summary_label.setWordWrap(
            True
        )



        button_layout = QHBoxLayout()


        self.close_button = QPushButton(
            "Cerrar"
        )


        self.close_button.clicked.connect(
            self.close
        )



        button_layout.addStretch()


        button_layout.addWidget(
            self.close_button
        )



        layout.addWidget(
            self.title_label
        )


        layout.addWidget(
            self.table
        )


        layout.addWidget(
            self.summary_label
        )


        layout.addLayout(
            button_layout
        )



    def load_detail(self):

        recipe = self.controller.get_recipe_by_id(
            self.recipe_id
        )


        supplies = self.controller.get_recipe_supplies(
            self.recipe_id
        )



        if recipe is None:

            return



        recipe_name = recipe[1]

        yield_quantity = recipe[2]

        unit_sale_price = recipe[3]



        self.title_label.setText(
            recipe_name
        )



        self.table.setRowCount(
            len(supplies)
        )



        total_cost = 0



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



            if presentation_quantity <= 0:

                continue



            unit_cost = (
                price /
                presentation_quantity
            )



            cost = (
                unit_cost *
                quantity
            )



            total_cost += cost



            display_name = name


            if brand:

                display_name += (
                    f" ({brand})"
                )



            self.table.setItem(
                row,
                0,
                QTableWidgetItem(
                    display_name
                )
            )



            self.table.setItem(
                row,
                1,
                QTableWidgetItem(
                    f"{quantity:g}"
                )
            )



            self.table.setItem(
                row,
                2,
                QTableWidgetItem(
                    unit
                )
            )



            self.table.setItem(
                row,
                3,
                QTableWidgetItem(
                    f"${cost:.0f}"
                )
            )



        self.table.resizeColumnsToContents()



        if yield_quantity > 0:

            unit_cost = (
                total_cost /
                yield_quantity
            )

        else:

            unit_cost = 0



        unit_profit = (
            unit_sale_price -
            unit_cost
        )



        margin = 0


        if unit_sale_price > 0:

            margin = (
                unit_profit /
                unit_sale_price
            ) * 100



        self.summary_label.setText(
            f"""
Rendimiento receta: {yield_quantity} unidades

Costo receta completa: ${total_cost:.0f}

Costo unitario: ${unit_cost:.0f}

Precio venta unitario: ${unit_sale_price:.0f}

Ganancia por unidad: ${unit_profit:.0f}

Margen: {margin:.1f}%
"""
        )