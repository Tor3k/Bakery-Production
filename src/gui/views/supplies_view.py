from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox
)

from controllers.supply_gui_controller import SupplyGUIController
from gui.views.supply_form import SupplyForm


class SuppliesView(QWidget):

    def __init__(self):

        super().__init__()

        self.controller = SupplyGUIController()

        self.build_ui()

        self.load_supplies()



    def build_ui(self):

        layout = QVBoxLayout(
            self
        )

        layout.setContentsMargins(
            10,
            10,
            10,
            10
        )

        layout.setSpacing(
            10
        )


        title = QLabel(
            "Insumos"
        )

        title.setObjectName(
            "pageTitle"
        )


        description = QLabel(
            "Gestiona los ingredientes y materiales disponibles."
        )


        self.table = QTableWidget()


        self.table.setColumnCount(
            6
        )


        self.table.setHorizontalHeaderLabels(
            [
                "ID",
                "Nombre",
                "Marca",
                "Formato",
                "Precio",
                "Costo unitario"
            ]
        )


        self.table.setSelectionBehavior(
            QTableWidget.SelectRows
        )


        self.table.setSelectionMode(
            QTableWidget.SingleSelection
        )



        buttons_layout = QHBoxLayout()


        self.new_button = QPushButton(
            "+ Nuevo"
        )


        self.edit_button = QPushButton(
            "Editar"
        )


        self.new_button.setObjectName(
            "actionButton"
        )


        self.edit_button.setObjectName(
            "actionButton"
        )


        self.new_button.setMinimumHeight(
            35
        )


        self.edit_button.setMinimumHeight(
            35
        )



        buttons_layout.addWidget(
            self.new_button
        )


        buttons_layout.addWidget(
            self.edit_button
        )


        buttons_layout.addStretch()



        self.new_button.clicked.connect(
            self.open_form
        )


        self.edit_button.clicked.connect(
            self.edit_supply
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


        layout.addLayout(
            buttons_layout
        )



    def load_supplies(self):

        supplies = self.controller.get_supplies()


        self.table.setRowCount(
            len(supplies)
        )


        for row, supply in enumerate(supplies):

            values = [

                str(supply.id),

                supply.name,

                supply.brand or "",

                supply.presentation_format,

                f"${supply.price:.0f}",

                f"${supply.calculate_unit_price():g}"
            ]



            for column, value in enumerate(values):

                self.table.setItem(
                    row,
                    column,
                    QTableWidgetItem(
                        value
                    )
                )



        self.table.resizeColumnsToContents()



    def edit_supply(self):

        selected_row = self.table.currentRow()


        if selected_row == -1:

            QMessageBox.warning(
                self,
                "Error",
                "Seleccione un insumo para editar."
            )

            return



        id_item = self.table.item(
            selected_row,
            0
        )


        if id_item is None:

            QMessageBox.warning(
                self,
                "Error",
                "No se pudo obtener el insumo seleccionado."
            )

            return



        supply_id = int(
            id_item.text()
        )



        supply = self.controller.get_supply_by_id(
            supply_id
        )


        if supply is None:

            QMessageBox.warning(
                self,
                "Error",
                "No se encontró el insumo."
            )

            return



        form = SupplyForm(
            self,
            supply
        )


        if form.exec():

            self.load_supplies()



    def open_form(self):

        form = SupplyForm(
            self
        )


        if form.exec():

            self.load_supplies()