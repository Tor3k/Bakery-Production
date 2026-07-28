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

from controllers.recipe_gui_controller import RecipeGUIController
from gui.views.recipe_form import RecipeForm
from gui.views.recipe_edit import RecipeEdit
from gui.views.recipe_detail import RecipeDetail


class RecipesView(QWidget):

    def __init__(self):

        super().__init__()

        self.controller = RecipeGUIController()

        self.build_ui()

        self.load_recipes()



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
            "Recetas"
        )


        title.setObjectName(
            "pageTitle"
        )



        description = QLabel(
            "Gestiona recetas, rendimientos y costos de producción."
        )



        self.table = QTableWidget()


        self.table.setColumnCount(
            4
        )


        self.table.setHorizontalHeaderLabels(
            [
                "ID",
                "Nombre",
                "Rendimiento",
                "Precio unidad"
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
            "+ Nueva"
        )


        self.edit_button = QPushButton(
            "Editar"
        )


        self.detail_button = QPushButton(
            "Detalle"
        )



        self.new_button.setObjectName(
            "actionButton"
        )


        self.edit_button.setObjectName(
            "actionButton"
        )


        self.detail_button.setObjectName(
            "actionButton"
        )



        self.new_button.setMinimumHeight(
            35
        )


        self.edit_button.setMinimumHeight(
            35
        )


        self.detail_button.setMinimumHeight(
            35
        )



        buttons_layout.addWidget(
            self.new_button
        )


        buttons_layout.addWidget(
            self.edit_button
        )


        buttons_layout.addWidget(
            self.detail_button
        )


        buttons_layout.addStretch()



        self.new_button.clicked.connect(
            self.open_form
        )


        self.edit_button.clicked.connect(
            self.open_edit
        )


        self.detail_button.clicked.connect(
            self.open_detail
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



    def load_recipes(self):

        recipes = self.controller.get_recipes()


        self.table.setRowCount(
            len(recipes)
        )



        for row, recipe in enumerate(recipes):


            self.table.setItem(
                row,
                0,
                QTableWidgetItem(
                    str(recipe[0])
                )
            )


            self.table.setItem(
                row,
                1,
                QTableWidgetItem(
                    recipe[1]
                )
            )


            self.table.setItem(
                row,
                2,
                QTableWidgetItem(
                    f"{recipe[2]} unidades"
                )
            )


            self.table.setItem(
                row,
                3,
                QTableWidgetItem(
                    f"${recipe[3]:.0f}"
                )
            )



        self.table.resizeColumnsToContents()



    def open_form(self):

        form = RecipeForm(
            self
        )


        if form.exec():

            self.load_recipes()



    def open_edit(self):

        selected_row = self.table.currentRow()


        if selected_row == -1:

            QMessageBox.warning(
                self,
                "Error",
                "Seleccione una receta para editar."
            )

            return



        recipe_id = int(
            self.table.item(
                selected_row,
                0
            ).text()
        )



        form = RecipeEdit(
            recipe_id,
            self
        )



        if form.exec():

            self.load_recipes()



    def open_detail(self):

        selected_row = self.table.currentRow()


        if selected_row == -1:

            QMessageBox.warning(
                self,
                "Error",
                "Seleccione una receta para ver el detalle."
            )

            return



        recipe_id = int(
            self.table.item(
                selected_row,
                0
            ).text()
        )



        detail = RecipeDetail(
            recipe_id,
            self
        )


        detail.exec()