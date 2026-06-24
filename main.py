from funciones import (
    cargar_json,
    listar_por_raza,
    modificar_personaje,
    eliminar_personaje,
    ordenar_personajes,
    mayor_tecnicas,
    menor_transformaciones,
    guardar_json
)

personajes = []

def menu():
    print("""
    ========= CAPSULE CORP =========
    1. Cargar personajes
    2. Listar por raza
    3. Modificar personaje
    4. Eliminar personaje
    5. Ordenar
    6. Mayor cantidad de tecnicas
    7. Menor cantidad de transformaciones
    8. Guardar y salir
    ================================
    """)

while True:
    menu()
    opcion = int(input("Ingrese opcion: "))
    if opcion == 1:
        personajes = cargar_json()
        print("Personajes cargados correctamente")
    elif opcion == 2:
        listar_por_raza(personajes)
    elif opcion == 3:
        modificar_personaje(personajes)
    elif opcion == 4:
        eliminar_personaje(personajes)
    elif opcion == 5:
        ordenar_personajes(personajes)
    elif opcion == 6:
        mayor_tecnicas(personajes)
    elif opcion == 7:
        menor_transformaciones(personajes)
    elif opcion == 8:
        guardar_json(personajes)
        print("Programa finalizado")
        break
    else:
        print("Opcion incorrecta")