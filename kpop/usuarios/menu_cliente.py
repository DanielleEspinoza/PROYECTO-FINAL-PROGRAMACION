"""
Módulo: menu_cliente.py
Parte C - Menú del cliente - Sebastian Cortes
Descripción: muestra las opciones disponibles para los clientes.
"""


def mostrar_menu_cliente():

    print("\n====================================")
    print("          MENÚ DEL CLIENTE")
    print("====================================")
    print("1. Mostrar cartelera de conciertos")
    print("2. Ordenar conciertos por fecha")
    print("3. Ordenar conciertos por precio")
    print("4. Buscar conciertos por artista")
    print("5. Agregar entradas al carrito")
    print("6. Eliminar entradas del carrito")
    print("7. Mostrar carrito")
    print("8. Consultar total de la compra")
    print("9. Finalizar compra")
    print("10. Volver al menú principal")

    opcion = input("\nSeleccione una opción: ")

    return opcion
