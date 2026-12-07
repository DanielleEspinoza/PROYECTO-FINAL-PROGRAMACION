"""
Módulo: menu_administrador.py
Parte C - Menú del administrador - Sebastian Cortes
Descripción: muestra las opciones disponibles para el administrador.
"""


def mostrar_menu_administrador():
    """Muestra el menú de opciones del administrador."""

    print("\n====================================")
    print("       MENÚ DEL ADMINISTRADOR")
    print("====================================")
    print("1. Cargar conciertos desde archivo CSV")
    print("2. Procesar compras desde archivo JSON")
    print("3. Agregar un concierto")
    print("4. Mostrar cartelera")
    print("5. Consultar reporte de ventas")
    print("6. Buscar una factura")
    print("7. Guardar cartelera")
    print("8. Volver al menú principal")

    opcion = input("\nSeleccione una opción: ")

    return opcion
