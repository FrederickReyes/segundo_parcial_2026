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
    Pide el nombre de un personaje, y si lo encuentra en la lista,
    permite modificar uno de sus datos.

    Parámetro: personajes (lista de diccionarios) con todos los personajes.

    No devuelve nada, modifica directamente el diccionario encontrado.
    """

    nombre_buscar = input("Ingrese el nombre del personaje a modificar: ")

    encontrado = False

    for personaje in personajes:

        if encontrado == False and personaje["nombre"].lower() == nombre_buscar.lower():

            encontrado = True

            print("Personaje encontrado")
            print(personaje)

            dato = input("¿Qué dato desea modificar?: ")

            if dato == "transformaciones" or dato == "tecnicas":

                print("Ese dato no se puede modificar desde esta opción")

            elif dato in personaje:

                nuevo_valor = input("Ingrese el nuevo valor: ")

                # Si el dato es numerico, lo convertimos a numero.
                # Si no, lo dejamos como texto.
                if dato == "edad" or dato == "nivel_poder":

                    nuevo_valor = int(nuevo_valor)

                personaje[dato] = nuevo_valor

                print("Modificación realizada correctamente")

            else:

                print("Ese dato no existe")

    if encontrado == False:

        print("No se encontró el personaje")

    return None


def eliminar_personaje(personajes: list) -> None:
    """
    Pide al usuario el nombre de un personaje y, si existe en la lista,
    lo elimina.

    Parámetro: personajes (lista de diccionarios) con todos los personajes.

    No devuelve nada. Elimina el personaje directamente de la lista
    que se le pasó por parámetro.
    """

    nombre_buscar = input("Ingrese el nombre del personaje a eliminar: ")

    encontrado = False

    personaje_a_eliminar = None

    for personaje in personajes:

        if encontrado == False and personaje["nombre"].lower() == nombre_buscar.lower():

            encontrado = True

            personaje_a_eliminar = personaje

    if encontrado == True:

        personajes.remove(personaje_a_eliminar)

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
    Busca, dentro de la lista de personajes, cuál es el que tiene
    más técnicas registradas y muestra sus datos.

    Parámetro: personajes (lista de diccionarios) con todos los personajes.

    No devuelve nada, solo imprime los datos del personaje encontrado.
    """

    personaje_mayor = None

    cantidad_mayor = 0

    for personaje in personajes:

        cantidad_tecnicas = len(personaje["tecnicas"])

        if cantidad_tecnicas > cantidad_mayor:

            cantidad_mayor = cantidad_tecnicas

            personaje_mayor = personaje

    if personaje_mayor != None:

        print("----------------------")
        print("Personaje con más técnicas")

        print("Nombre:", personaje_mayor["nombre"])
        print("Raza:", personaje_mayor["raza"])
        print("Nivel de poder:", personaje_mayor["nivel_poder"])
        print("Cantidad de técnicas:", cantidad_mayor)

    return None


def menor_transformaciones(personajes: list) -> None:
    """
    Busca, dentro de la lista de personajes, cuál es el que tiene
    menos transformaciones registradas y muestra sus datos.

    Parámetro: personajes (lista de diccionarios) con todos los personajes.

    No devuelve nada, solo imprime los datos del personaje encontrado.
    """

    personaje_menor = None

    cantidad_menor = None

    for personaje in personajes:

        cantidad_transformaciones = len(personaje["transformaciones"])

        if cantidad_menor == None or cantidad_transformaciones < cantidad_menor:

            cantidad_menor = cantidad_transformaciones

            personaje_menor = personaje

    if personaje_menor != None:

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