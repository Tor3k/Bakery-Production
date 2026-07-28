from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QInputDialog,
    QStackedWidget
)

from controllers.production_controller import ProductionController
from gui.views.production_form import ProductionForm
from gui.views.production_detail import ProductionDetail
from gui.views.production_history import ProductionHistory


class ProductionView(QWidget):

    def __init__(self):

        super().__init__()

        self.controller = ProductionController()

        self.build_ui()

        self.load_productions()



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



        self.stack = QStackedWidget()



        self.main_view = QWidget()

        self.build_main_view()



        self.history_view = ProductionHistory(
            self.show_main_view
        )



        self.stack.addWidget(
            self.main_view
        )


        self.stack.addWidget(
            self.history_view
        )



        layout.addWidget(
            self.stack
        )



    def build_main_view(self):

        layout = QVBoxLayout(
            self.main_view
        )



        title = QLabel(
            "Producción"
        )


        title.setObjectName(
            "pageTitle"
        )



        description = QLabel(
            "Registra nuevas producciones y controla su estado."
        )



        self.table = QTableWidget()


        self.table.setColumnCount(
            5
        )


        self.table.setHorizontalHeaderLabels(
            [
                "ID",
                "Receta",
                "Cantidad",
                "Estado",
                "Fecha"
            ]
        )



        new_layout = QHBoxLayout()



        self.new_button = QPushButton(
            "+ Nueva producción"
        )


        self.new_button.setObjectName(
            "actionButton"
        )


        self.new_button.setMinimumHeight(
            45
        )



        new_layout.addWidget(
            self.new_button
        )


        new_layout.addStretch()



        buttons_layout = QHBoxLayout()



        self.detail_button = QPushButton(
            "Ver detalle"
        )


        self.cancel_button = QPushButton(
            "Cancelar producción"
        )


        self.history_button = QPushButton(
            "Historial"
        )



        for button in [
            self.detail_button,
            self.cancel_button,
            self.history_button
        ]:

            button.setObjectName(
                "actionButton"
            )



        buttons_layout.addWidget(
            self.detail_button
        )


        buttons_layout.addWidget(
            self.cancel_button
        )


        buttons_layout.addWidget(
            self.history_button
        )


        buttons_layout.addStretch()



        layout.addWidget(
            title
        )


        layout.addWidget(
            description
        )


        layout.addLayout(
            new_layout
        )


        layout.addWidget(
            self.table
        )


        layout.addLayout(
            buttons_layout
        )



        self.new_button.clicked.connect(
            self.open_form
        )


        self.detail_button.clicked.connect(
            self.open_detail
        )


        self.cancel_button.clicked.connect(
            self.cancel_production
        )


        self.history_button.clicked.connect(
            self.show_history
        )



    def load_productions(self):

        productions = self.controller.get_history()


        self.table.setRowCount(
            len(productions)
        )


        for row, production in enumerate(productions):

            values = [

                str(production.id),

                production.recipe_name,

                str(production.quantity),

                self.get_status_text(
                    production
                ),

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


        self.table.resizeColumnsToContents()



    def show_history(self):

        self.history_view.load_history()

        self.stack.setCurrentWidget(
            self.history_view
        )



    def show_main_view(self):

        self.load_productions()

        self.stack.setCurrentWidget(
            self.main_view
        )



    def get_status_text(
        self,
        production
    ):

        if production.status == "cancelled":

            return "❌ Cancelada"


        return "✅ Completada"



    def open_form(self):

        form = ProductionForm(
            self
        )


        if form.exec():

            self.load_productions()



    def open_detail(self):

        row = self.table.currentRow()


        if row == -1:

            QMessageBox.warning(
                self,
                "Error",
                "Seleccione una producción para ver el detalle."
            )

            return



        production_id = int(
            self.table.item(
                row,
                0
            ).text()
        )



        detail = ProductionDetail(
            production_id,
            self
        )


        detail.exec()



    def cancel_production(self):

        row = self.table.currentRow()


        if row == -1:

            QMessageBox.warning(
                self,
                "Error",
                "Seleccione una producción."
            )

            return



        production_id = int(
            self.table.item(
                row,
                0
            ).text()
        )



        production = self.controller.get_production_by_id(
            production_id
        )



        if production is None:

            QMessageBox.warning(
                self,
                "Error",
                "No se encontró la producción."
            )

            return



        if production.status == "cancelled":

            QMessageBox.warning(
                self,
                "Error",
                "Esta producción ya fue cancelada."
            )

            return



        reason, ok = QInputDialog.getText(
            self,
            "Cancelar producción",
            "Motivo de cancelación:"
        )



        if not ok:

            return



        if not reason.strip():

            QMessageBox.warning(
                self,
                "Error",
                "Debe ingresar un motivo."
            )

            return



        self.controller.cancel_production(
            production_id,
            reason
        )


        msg = QMessageBox(
            self
        )


        msg.setWindowTitle(
            "Éxito"
        )


        msg.setText(
            "Producción cancelada."
        )


        msg.setIcon(
            QMessageBox.NoIcon
        )


        msg.exec()



        self.load_productions()