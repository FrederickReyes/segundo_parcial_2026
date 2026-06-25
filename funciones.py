import json


def cargar_json() -> list:
    """
    Abre el archivo dragon_ball.json y devuelve su contenido
    como una lista de diccionarios (uno por personaje).
    """
    archivo = open("dragon_ball.json", "r")
    datos = json.load(archivo)
    archivo.close()
    return datos



def listar_por_raza(personajes: list) -> None:
    """
    Pide al usuario una raza y muestra por pantalla los datos
    de todos los personajes que pertenezcan a esa raza.
    """

    raza_buscar = input("Ingrese la raza que desea buscar: ")

    encontrado = False

    for personaje in personajes:

        if personaje["raza"].lower() == raza_buscar.lower():

            print("----------------------")
            print("Nombre:", personaje["nombre"])
            print("Raza:", personaje["raza"])
            print("Nivel de poder:", personaje["nivel_poder"])
            print("Planeta:", personaje["planeta"])
            print("Edad:", personaje["edad"])
            print("Alineación:", personaje["alineacion"])

            encontrado = True

    if encontrado == False:

        print("No se encontraron personajes de esa raza")

    return None


def modificar_personaje(personajes: list) -> None:
    """
    Busca un personaje por nombre y permite modificar uno de sus datos.

    Parámetro:
    personajes (list): lista de diccionarios con personajes.

    No devuelve nada. Modifica directamente el diccionario encontrado.
    """

    nombre_buscar = input("Ingrese el nombre del personaje a modificar: ")

    encontrado = False

    for personaje in personajes:

        if personaje["nombre"].lower() == nombre_buscar.lower():

            encontrado = True

            print("Personaje encontrado")
            print(personaje)

            dato = input("Dato a modificar (nombre/raza/nivel de poder/planeta/edad/alineacion): ")


            if dato == "nombre":

                personaje["nombre"] = input("Ingrese nuevo nombre: ")


            elif dato == "raza":

                personaje["raza"] = input("Ingrese nueva raza: ")


            elif dato == "nivel de poder":

                personaje["nivel_poder"] = int(input("Ingrese nuevo nivel de poder: "))


            elif dato == "planeta":

                personaje["planeta"] = input("Ingrese nuevo planeta: ")


            elif dato == "edad":

                personaje["edad"] = int(input("Ingrese nueva edad: "))


            elif dato == "alineacion":

                personaje["alineacion"] = input("Ingrese nueva alineacion: ")


            else:

                print("Dato incorrecto")


            print("Modificación realizada correctamente")

            break


    if encontrado == False:

        print("No se encontró el personaje")


    return None


def eliminar_personaje(personajes: list) -> None:
    """
    Pide al usuario el nombre de un personaje y lo elimina de la lista
    si existe.

    Parametro:
    personajes (list): lista de diccionarios con los personajes.

    No devuelve nada. Modifica directamente la lista recibida.
    """

    nombre_buscar = input("Ingrese el nombre del personaje a eliminar: ")

    eliminado = False

    for personaje in personajes:

        if personaje["nombre"].lower() == nombre_buscar.lower():

            personajes.remove(personaje)

            eliminado = True

            break

    if eliminado == True:

        print("Personaje eliminado correctamente")

    else:

        print("No se encontró el personaje")

    return None


def ordenar_personajes(personajes: list) -> None:
    """
    Pide al usuario un criterio (nombre, raza o edad) y ordena una
    COPIA de la lista de personajes según ese criterio, usando el
    método de la burbuja (comparar e intercambiar de a pares).

    Parámetro: personajes (lista de diccionarios) con todos los personajes.

    No devuelve nada, solo imprime la lista ya ordenada. La lista
    original (personajes) no se modifica, porque trabajamos sobre
    una copia.
    """

    copia_personajes = personajes.copy()

    criterio = input("""
    Ordenar por:
    nombre
    raza
    edad

    Ingrese criterio:
    """)

    if criterio == "nombre" or criterio == "raza" or criterio == "edad":

        for i in range(len(copia_personajes) - 1):

            for j in range(len(copia_personajes) - 1 - i):

                if criterio == "nombre":

                    if copia_personajes[j]["nombre"] > copia_personajes[j + 1]["nombre"]:

                        aux = copia_personajes[j]
                        copia_personajes[j] = copia_personajes[j + 1]
                        copia_personajes[j + 1] = aux

                elif criterio == "raza":

                    if copia_personajes[j]["raza"] > copia_personajes[j + 1]["raza"]:

                        aux = copia_personajes[j]
                        copia_personajes[j] = copia_personajes[j + 1]
                        copia_personajes[j + 1] = aux

                elif criterio == "edad":

                    if copia_personajes[j]["edad"] > copia_personajes[j + 1]["edad"]:

                        aux = copia_personajes[j]
                        copia_personajes[j] = copia_personajes[j + 1]
                        copia_personajes[j + 1] = aux

        for personaje in copia_personajes:

            print("----------------")
            print("Nombre:", personaje["nombre"])
            print("Raza:", personaje["raza"])
            print("Edad:", personaje["edad"])

    else:

        print("Criterio inválido")

    return None


def mayor_tecnicas(personajes: list) -> None:
    """
    Busca el personaje que tiene mayor cantidad de técnicas
    dentro de la lista y muestra sus datos.

    Parámetro:
    personajes (list): lista de diccionarios con personajes.

    No devuelve nada, solo muestra el resultado.
    """

    personaje_mayor = personajes[0]

    cantidad_mayor = len(personajes[0]["tecnicas"])

    for personaje in personajes:

        cantidad_tecnicas = len(personaje["tecnicas"])

        if cantidad_tecnicas > cantidad_mayor:

            cantidad_mayor = cantidad_tecnicas

            personaje_mayor = personaje


    print("----------------------")
    print("Personaje con más técnicas")

    print("Nombre:", personaje_mayor["nombre"])
    print("Raza:", personaje_mayor["raza"])
    print("Nivel de poder:", personaje_mayor["nivel_poder"])
    print("Cantidad de técnicas:", cantidad_mayor)

    return None


def menor_transformaciones(personajes: list) -> None:
    """
    Busca el personaje que tiene menor cantidad de transformaciones
    dentro de la lista y muestra sus datos.

    Parámetro:
    personajes (list): lista de diccionarios con personajes.

    No devuelve nada, solo muestra el resultado.
    """

    personaje_menor = personajes[0]

    cantidad_menor = len(personajes[0]["transformaciones"])

    for personaje in personajes:

        cantidad_transformaciones = len(personaje["transformaciones"])

        if cantidad_transformaciones < cantidad_menor:

            cantidad_menor = cantidad_transformaciones

            personaje_menor = personaje


    print("----------------------")
    print("Personaje con menos transformaciones")

    print("Nombre:", personaje_menor["nombre"])
    print("Raza:", personaje_menor["raza"])
    print("Nivel de poder:", personaje_menor["nivel_poder"])
    print("Cantidad de transformaciones:", cantidad_menor)

    return None


def guardar_json(personajes: list) -> None:
    """
    Guarda la lista de personajes (con todos los cambios hechos
    durante la ejecución del programa) en el archivo dragon_ball.json.

    Parámetro: personajes (lista de diccionarios) con todos los personajes.

    No devuelve nada, solo escribe los datos en el archivo.
    """

    archivo = open("dragon_ball.json", "w")

    json.dump(personajes, archivo, indent=4)

    archivo.close()

    print("Cambios guardados correctamente")

    return None
