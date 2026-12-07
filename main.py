
"""
Módulo: main.py
Parte C - Programa principal - Sebastian Cortes
Descripción: inicia el sistema de venta de entradas para conciertos.
"""

from kpop.usuarios.administrador import Administrador
from kpop.usuarios.cliente import Cliente
from kpop.usuarios.menu_administrador import mostrar_menu_administrador
from kpop.usuarios.menu_cliente import mostrar_menu_cliente
from kpop.modelos.cartelera import Cartelera
from kpop.facturacion.registro_facturas import RegistroFacturas


def mostrar_menu_principal():
    """Muestra el menú principal del sistema."""

    print("\n====================================")
    print("     SISTEMA DE VENTA DE ENTRADAS")
    print("====================================")
    print("1. Administrador")
    print("2. Cliente")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    return opcion


def iniciar_programa():
    """Controla el inicio y cierre del programa."""

    registro_facturas = RegistroFacturas()

    while True:
        opcion = mostrar_menu_principal()

        if opcion == "1":
            administrador = Administrador("Administrador")
            print("\nBienvenido,", administrador.nombre)

            while True:
                opcion_admin = mostrar_menu_administrador()

                if opcion_admin == "8":
                    print("\nRegresando al menú principal...")
                    break

                if opcion_admin == "1":
                    cartelera = Cartelera()
                    cartelera.cargar_csv("datos/conciertos.csv")

                elif opcion_admin == "4":
                    cartelera = Cartelera()
                    conciertos = cartelera.listar_conciertos()

                    if len(conciertos) == 0:
                        print("\nNo hay conciertos cargados.")
                        print("Primero debe cargar un archivo CSV.")

                    else:
                        print("\n--- CARTELERA DE CONCIERTOS ---")

                        for concierto in conciertos:
                            print(concierto)

                elif opcion_admin == "3":
                    cartelera = Cartelera()
                    cartelera.agregar_desde_consola()

                elif opcion_admin == "7":
                    cartelera = Cartelera()
                    cartelera.guardar_csv("datos/conciertos.csv")

                elif opcion_admin == "5":
                    cartelera = Cartelera()
                    conciertos = cartelera.listar_conciertos()

                    if len(conciertos) == 0:
                        print("\nNo hay conciertos cargados.")

                    else:
                        print("\n====================================")
                        print("          REPORTE DE VENTAS")
                        print("====================================")

                        total_normales = 0
                        total_vip = 0
                        ingresos_totales = 0

                        for concierto in conciertos:

                            ingresos_normales = (
                                concierto.vendidas_normales * concierto.precio_normal
                            )

                            ingresos_vip = (
                                concierto.vendidas_vip * concierto.precio_vip
                            )

                            ingresos_concierto = ingresos_normales + ingresos_vip

                            print("\nConcierto:", concierto.nombre)
                            print("Artista:", concierto.artista)
                            print("Entradas normales vendidas:", concierto.vendidas_normales)
                            print("Entradas VIP vendidas:", concierto.vendidas_vip)
                            print(f"Ingresos: ${ingresos_concierto:.2f}")

                            total_normales += concierto.vendidas_normales
                            total_vip += concierto.vendidas_vip
                            ingresos_totales += ingresos_concierto

                        print("\n====================================")
                        print("          TOTALES GENERALES")
                        print("====================================")
                        print("Entradas normales:", total_normales)
                        print("Entradas VIP:", total_vip)
                        print(f"Ingresos totales: ${ingresos_totales:.2f}")

                elif opcion_admin == "6":
                    numero_buscado = input("\nIngrese el número de factura: ")

                    factura = registro_facturas.buscar_factura(numero_buscado)

                    if factura is None:
                        print("\nNo se encontró una factura con ese número.")

                    else:
                        print("\n====================================")
                        print("          FACTURA ENCONTRADA")
                        print("====================================")
                        print(factura)

                elif opcion_admin == "2":
                    print("\nEsta funcionalidad estará disponible próximamente.")

                else:
                    print("\nOpción inválida. Intente nuevamente.")

        elif opcion == "2":
            cliente = Cliente("Cliente")
            print("\nBienvenido,", cliente.nombre)

            while True:
                opcion_cliente = mostrar_menu_cliente()

                if opcion_cliente == "10":
                    print("\nRegresando al menú principal...")
                    break

                elif opcion_cliente == "2":
                    cartelera = Cartelera()
                    conciertos = cartelera.listar_conciertos()

                    if len(conciertos) == 0:
                        print("\nNo hay conciertos cargados.")
                        print("Primero debe cargar un archivo CSV.")

                    else:
                        conciertos.sort()

                        print("\n--- CONCIERTOS ORDENADOS POR FECHA ---")

                        for concierto in conciertos:
                            print(concierto)

                elif opcion_cliente == "3":
                    cartelera = Cartelera()
                    conciertos = cartelera.listar_conciertos()

                    if len(conciertos) == 0:
                        print("\nNo hay conciertos cargados.")
                        print("Primero debe cargar un archivo CSV.")

                    else:
                        for i in range(len(conciertos)):
                            for j in range(i + 1, len(conciertos)):
                                if conciertos[i].precio_normal > conciertos[j].precio_normal:
                                    temporal = conciertos[i]
                                    conciertos[i] = conciertos[j]
                                    conciertos[j] = temporal

                        print("\n--- CONCIERTOS ORDENADOS POR PRECIO ---")

                        for concierto in conciertos:
                            print(concierto)

                elif opcion_cliente == "4":
                    cartelera = Cartelera()
                    conciertos = cartelera.listar_conciertos()

                    if len(conciertos) == 0:
                        print("\nNo hay conciertos cargados.")
                        print("Primero debe cargar un archivo CSV.")

                    else:
                        artista_buscado = input(
                            "\nIngrese el nombre del artista: "
                        )

                        encontrados = 0

                        for concierto in conciertos:
                            if artista_buscado.lower() in concierto.artista.lower():
                                print(concierto)
                                encontrados += 1

                        if encontrados == 0:
                            print("\nNo se encontraron conciertos de ese artista.")

                elif opcion_cliente == "1":
                    cartelera = Cartelera()
                    conciertos = cartelera.listar_conciertos()

                    if len(conciertos) == 0:
                        print("\nNo hay conciertos cargados.")

                    else:
                        print("\n====================================")
                        print("          CARTELERA DE CONCIERTOS")
                        print("====================================")

                        for concierto in conciertos:
                            print("\nConcierto:", concierto.nombre)
                            print("Artista:", concierto.artista)
                            print("Fecha:", concierto.fecha)
                            print("Lugar:", concierto.lugar)
                            print(f"Precio normal: ${concierto.precio_normal:.2f}")
                            print(f"Precio VIP: ${concierto.precio_vip:.2f}")
                            print("------------------------------------")

                elif opcion_cliente in ("5", "6", "7", "8", "9"):
                    print("\nEsta funcionalidad estará disponible próximamente.")

                else:
                    print("\nOpción inválida. Intente nuevamente.")

        elif opcion == "3":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")


if __name__ == "__main__":
    iniciar_programa()
