from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QStackedWidget
)

from gui.views.supplies_view import SuppliesView
from gui.views.recipes_view import RecipesView
from gui.views.production_view import ProductionView


class MainWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "Bakery Production"
        )

        self.resize(
            1000,
            700
        )

        self.build_ui()



    def build_ui(self):

        central_widget = QWidget()

        self.setCentralWidget(
            central_widget
        )


        main_layout = QVBoxLayout(
            central_widget
        )


        main_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )


        main_layout.setSpacing(
            0
        )



        content_layout = QHBoxLayout()


        content_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )


        content_layout.setSpacing(
            0
        )



        sidebar_widget = QWidget()

        sidebar_widget.setObjectName(
            "sidebar"
        )


        sidebar_widget.setFixedWidth(
            220
        )



        sidebar_layout = QVBoxLayout(
            sidebar_widget
        )


        sidebar_layout.setContentsMargins(
            10,
            10,
            10,
            10
        )


        sidebar_layout.setSpacing(
            10
        )



        self.btn_supplies = QPushButton(
            "📦 Insumos"
        )


        self.btn_recipes = QPushButton(
            "📖 Recetas"
        )


        self.btn_production = QPushButton(
            "🏭 Producción"
        )



        sidebar_layout.addWidget(
            self.btn_supplies
        )


        sidebar_layout.addWidget(
            self.btn_recipes
        )


        sidebar_layout.addWidget(
            self.btn_production
        )


        sidebar_layout.addStretch()



        self.stack = QStackedWidget()



        self.supplies_view = SuppliesView()

        self.recipes_view = RecipesView()

        self.production_view = ProductionView()



        self.stack.addWidget(
            self.supplies_view
        )


        self.stack.addWidget(
            self.recipes_view
        )


        self.stack.addWidget(
            self.production_view
        )



        self.btn_supplies.clicked.connect(
            self.show_supplies
        )


        self.btn_recipes.clicked.connect(
            self.show_recipes
        )


        self.btn_production.clicked.connect(
            self.show_production
        )



        content_layout.addWidget(
            sidebar_widget
        )


        content_layout.addWidget(
            self.stack
        )



        self.status_label = QLabel(
            "Estado: Listo"
        )


        self.status_label.setObjectName(
            "statusBar"
        )


        self.status_label.setFixedHeight(
            28
        )



        main_layout.addLayout(
            content_layout
        )


        main_layout.addWidget(
            self.status_label
        )



    def show_supplies(self):

        self.stack.setCurrentIndex(
            0
        )



    def show_recipes(self):

        self.stack.setCurrentIndex(
            1
        )



    def show_production(self):

        self.stack.setCurrentIndex(
            2
        )