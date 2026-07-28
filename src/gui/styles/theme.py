APP_STYLE = """

QMainWindow {
    background: #f5f5f5;
}


QWidget {
    font-family: "Segoe UI";
    font-size: 10pt;
}


/* Barra lateral */

#sidebar {

    background: #2B2D31;

}


/* Botones del menú lateral */

#sidebar QPushButton {

    background: transparent;

    color: white;

    border: none;

    border-radius: 8px;

    padding: 10px;

    text-align: left;

}


#sidebar QPushButton:hover {

    background: #3A3D41;

}


#sidebar QPushButton:pressed {

    background: #4F8EF7;

}


/* Botones de acciones */

QPushButton#actionButton {

    background: #4F8EF7;

    color: white;

    border-radius: 8px;

    padding: 8px 15px;

    text-align: center;

}


QPushButton#actionButton:hover {

    background: #3A7BD5;

}


QPushButton#actionButton:pressed {

    background: #2F6BC0;

}


/* Área principal */

QStackedWidget {

    background: white;

}


/* Barra inferior */

#statusBar {

    background: #ECECEC;

    color: #444;

    padding-left: 10px;

}

"""