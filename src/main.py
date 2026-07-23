from database.database_setup import create_tables
from ui.menu import Menu


def main():

    create_tables()

    menu = Menu()

    menu.show()


if __name__ == "__main__":

    main()