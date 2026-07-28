import sys

from PySide6.QtWidgets import QApplication

from database.initializer import initialize_database

from gui.styles.theme import APP_STYLE
from gui.views.main_window import MainWindow



def main():

    initialize_database()


    app = QApplication(sys.argv)


    app.setStyleSheet(
        APP_STYLE
    )


    window = MainWindow()

    window.show()


    sys.exit(
        app.exec()
    )



if __name__ == "__main__":

    main()