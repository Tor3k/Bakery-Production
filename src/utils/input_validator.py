def get_float(message):

    while True:

        try:

            value = float(
                input(message)
            )

            return value


        except ValueError:

            print("\nIngrese un número válido.")



def get_positive_float(message):

    while True:

        value = get_float(message)

        if value > 0:

            return value

        print("\nEl valor debe ser mayor que cero.")



def get_non_negative_float(message):

    while True:

        value = get_float(message)

        if value >= 0:

            return value

        print("\nEl valor no puede ser negativo.")



def get_integer(message):

    while True:

        try:

            value = int(
                input(message)
            )

            return value


        except ValueError:

            print("\nIngrese un número entero válido.")



def get_positive_integer(message):

    while True:

        value = get_integer(message)

        if value > 0:

            return value

        print("\nEl valor debe ser mayor que cero.")



def get_non_negative_integer(message):

    while True:

        value = get_integer(message)

        if value >= 0:

            return value

        print("\nEl valor no puede ser negativo.")