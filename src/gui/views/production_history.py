from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QDateEdit
)

from PySide6.QtCore import QDate

from controllers.production_controller import ProductionController
from gui.views.production_detail import ProductionDetail


class ProductionHistory(QWidget):

    def __init__(
        self,
        back_callback
    ):

        super().__init__()

        self.controller = ProductionController()

        self.back_callback = back_callback

        self.build_ui()

        self.load_history()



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
            "Historial de producción"
        )


        title.setObjectName(
            "pageTitle"
        )



        description = QLabel(
            "Consulta costos, ingresos y ganancias por período."
        )



        filters_layout = QHBoxLayout()



        filters_layout.addWidget(
            QLabel("Desde:")
        )



        self.start_date = QDateEdit()


        self.start_date.setDate(
            QDate.currentDate().addDays(-30)
        )


        self.start_date.setCalendarPopup(
            True
        )


        filters_layout.addWidget(
            self.start_date
        )



        filters_layout.addWidget(
            QLabel("Hasta:")
        )



        self.end_date = QDateEdit()


        self.end_date.setDate(
            QDate.currentDate()
        )


        self.end_date.setCalendarPopup(
            True
        )


        filters_layout.addWidget(
            self.end_date
        )



        self.search_button = QPushButton(
            "Buscar"
        )


        filters_layout.addWidget(
            self.search_button
        )


        filters_layout.addStretch()



        self.summary_label = QLabel()


        self.summary_label.setWordWrap(
            True
        )



        self.table = QTableWidget()


        self.table.setColumnCount(
            7
        )


        self.table.setHorizontalHeaderLabels(
            [
                "ID",
                "Receta",
                "Cantidad",
                "Costo total",
                "Ingreso total",
                "Ganancia",
                "Fecha"
            ]
        )



        buttons_layout = QHBoxLayout()



        self.back_button = QPushButton(
            "← Volver a producción"
        )


        self.detail_button = QPushButton(
            "Detalle"
        )



        self.back_button.setObjectName(
            "actionButton"
        )


        self.detail_button.setObjectName(
            "actionButton"
        )



        buttons_layout.addWidget(
            self.back_button
        )


        buttons_layout.addWidget(
            self.detail_button
        )


        buttons_layout.addStretch()



        layout.addWidget(
            title
        )


        layout.addWidget(
            description
        )


        layout.addLayout(
            filters_layout
        )


        layout.addWidget(
            self.summary_label
        )


        layout.addWidget(
            self.table
        )


        layout.addLayout(
            buttons_layout
        )



        self.search_button.clicked.connect(
            self.search_by_date
        )


        self.detail_button.clicked.connect(
            self.open_detail
        )


        self.back_button.clicked.connect(
            self.back_callback
        )



    def load_history(
        self,
        productions=None
    ):

        if productions is None:

            productions = self.controller.get_history()



        self.table.clearContents()


        self.table.setRowCount(
            len(productions)
        )



        total_cost = 0

        total_income = 0

        total_profit = 0

        total_units = 0

        completed = 0



        for row, production in enumerate(productions):

            values = [

                str(production.id),

                production.recipe_name,

                str(production.quantity),

                f"${production.total_cost:.0f}",

                f"${production.total_income:.0f}",

                f"${production.total_profit:.0f}",

                production.production_date.strftime(
                    "%d/%m/%Y"
                )
            ]



            for column, value in enumerate(values):

                self.table.setItem(
                    row,
                    column,
                    QTableWidgetItem(
                        value
                    )
                )



            if production.status != "cancelled":

                completed += 1

                total_units += production.quantity

                total_cost += production.total_cost

                total_income += production.total_income

                total_profit += production.total_profit



        self.summary_label.setText(
            f"""
Resumen del período:

Producciones realizadas: {completed}

Unidades producidas: {total_units}

Costo total: ${total_cost:.0f}

Ingreso total: ${total_income:.0f}

Ganancia total: ${total_profit:.0f}
"""
        )


        self.table.resizeColumnsToContents()



    def search_by_date(self):

        start = self.start_date.date().toString(
            "yyyy-MM-dd"
        )


        end = self.end_date.date().addDays(
            1
        ).toString(
            "yyyy-MM-dd"
        )



        productions = self.controller.get_productions_by_date(
            start,
            end
        )


        self.load_history(
            productions
        )



    def open_detail(self):

        selected_row = self.table.currentRow()


        if selected_row == -1:

            QMessageBox.warning(
                self,
                "Error",
                "Seleccione una producción para ver el detalle."
            )

            return



        production_id = int(
            self.table.item(
                selected_row,
                0
            ).text()
        )



        detail = ProductionDetail(
            production_id,
            self
        )


        detail.exec()