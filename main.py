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
from datetime import date
from kpop.facturacion.exportadores import ExportadorCSV, ExportadorJSON
from kpop.excepciones import ErrorExportacionFactura
from kpop.compras.procesador import ProcesadorCompras
from kpop.facturacion.factura import Factura
from kpop.compras.carrito import Carrito
from kpop.excepciones import CompraInvalidaError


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
    historial_compras = {}
    ingresos_por_concierto = {}
    numero_factura = 1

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

                    ruta_csv = input(
                        "\nIngrese la ruta del archivo CSV (ej. datos/conciertos.csv): "
                    ).strip()

                    if ruta_csv == "":
                        print("\nDebe ingresar una ruta de archivo.")

                    else:
                        cartelera.cargar_csv(ruta_csv)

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
                    ruta_guardado = "datos/cartelera_actualizada.csv"

                    cartelera.guardar_csv(ruta_guardado)

                    print("\nCartelera actualizada guardada correctamente.")
                    print("Archivo:", ruta_guardado)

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

                            ingresos_concierto = ingresos_por_concierto.get(
                                concierto.id_concierto, 0)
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
                    cartelera = Cartelera()
                    conciertos = cartelera.listar_conciertos()

                    if len(conciertos) == 0:
                        print("\nNo hay conciertos cargados.")
                        print("Primero debe cargar un archivo CSV.")

                    else:
                        ruta_json = input(
                            "\nIngrese la ruta del archivo JSON de compras (ej. datos/compras.json): "
                        ).strip()

                        if ruta_json == "":
                            print("\nDebe ingresar una ruta de archivo.")

                        else:
                            procesador = ProcesadorCompras(historial_compras)
                            procesador.procesar(ruta_json)

                            print("\n====================================")
                            print("       RESUMEN DE COMPRAS")
                            print("====================================")

                            procesador.mostrar_resumen()

                            procesador.guardar_resumen(
                                "datos/resumen_compras.json"
                            )

                            compras_aceptadas = procesador.aceptadas

                            for compra in compras_aceptadas:
                                id_concierto = compra["concierto"].id_concierto

                                ingresos_por_concierto[id_concierto] = (
                                    ingresos_por_concierto.get(id_concierto, 0) + compra["total"]
                                )

                                factura = Factura(
                                    f"F-{numero_factura:03d}",
                                    compra["cliente"],
                                    date.today(),
                                    compra["concierto"],
                                    compra["normales"],
                                    compra["vip"],
                                    str(compra["descuento"]),
                                    compra["total"]
                                )

                                registro_facturas.agregar_factura(factura)

                                print("\nFactura generada:")
                                print(factura)

                                print("\nSeleccione el formato de la factura:")
                                print("1. CSV")
                                print("2. JSON")

                                while True:
                                    formato = input("Seleccione una opción: ")

                                    if formato == "1":
                                        exportador = ExportadorCSV()
                                        extension = "csv"
                                        break

                                    elif formato == "2":
                                        exportador = ExportadorJSON()
                                        extension = "json"
                                        break

                                    else:
                                        print("Opción inválida. Seleccione 1 o 2.")

                                nombre_archivo = input(
                                    "Ingrese el nombre del archivo (sin extensión): "
                                ).strip()

                                if nombre_archivo == "":
                                    nombre_archivo = f"factura_{factura.numero_factura}"

                                ruta = f"datos/{nombre_archivo}.{extension}"

                                try:
                                    exportador.exportar(factura, ruta)
                                    print(f"Factura exportada correctamente: {ruta}")

                                except ErrorExportacionFactura as error:
                                    print("\nNo se pudo exportar la factura:")
                                    print(error)

                                numero_factura += 1


                else:
                    print("\nOpción inválida. Intente nuevamente.")

        elif opcion == "2":
            nombre_cliente = ""

            while nombre_cliente == "":
                nombre_cliente = input(
                    "\nIngrese su nombre: "
                ).strip()

                if nombre_cliente == "":
                    print("El nombre no puede estar vacío. Intente nuevamente.")

            cliente = Cliente(nombre_cliente)
            print("\nBienvenido,", cliente.nombre)
            carrito = Carrito(cliente.nombre, historial_compras)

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

                elif opcion_cliente == "5":
                    cartelera = Cartelera()
                    conciertos = cartelera.listar_conciertos()

                    if len(conciertos) == 0:
                        print("\nNo hay conciertos cargados.")

                    else:
                        print("\n--- CONCIERTOS DISPONIBLES ---")

                        for concierto in conciertos:
                            print(concierto)

                        id_concierto = input(
                            "\nIngrese el ID del concierto: "
                        )

                        normales = input("Cantidad de entradas normales: ")
                        vip = input("Cantidad de entradas VIP: ")

                        try:
                            carrito.agregar(id_concierto, normales, vip)
                            print("\n¡Entradas agregadas correctamente!")

                        except CompraInvalidaError as error:
                            print("\nNo se pudo agregar la compra:")
                            print(error)


                elif opcion_cliente == "6":
                    if carrito.esta_vacio:
                        print("\nEl carrito está vacío.")

                    else:
                        print("\n--- ELIMINAR ENTRADAS ---")
                        carrito.mostrar()

                        id_concierto = input(
                            "\nIngrese el ID del concierto: "
                        )

                        normales = input("Cantidad de entradas normales a eliminar: ")
                        vip = input("Cantidad de entradas VIP a eliminar: ")

                        try:
                            carrito.eliminar(id_concierto, normales, vip)
                            print("\n¡Entradas eliminadas correctamente!")

                        except CompraInvalidaError as error:
                            print("\nNo se pudieron eliminar las entradas:")
                            print(error)

                elif opcion_cliente == "7":
                    print("\n--- CONTENIDO DEL CARRITO ---")
                    carrito.mostrar()

                elif opcion_cliente == "8":
                    if carrito.esta_vacio:
                        print("\nEl carrito está vacío.")

                    else:
                        print("\n====================================")
                        print("          TOTAL DE LA COMPRA")
                        print("====================================")
                        print(f"Total a pagar: ${carrito.total:.2f}")


                elif opcion_cliente == "9":
                    if carrito.esta_vacio:
                        print("\nEl carrito está vacío.")

                    else:
                        carrito.mostrar()

                        confirmacion = input(
                            "\n¿Desea confirmar la compra? (S/N): "
                        ).strip().upper()

                        if confirmacion == "S":
                            try:
                                compras_realizadas = carrito.confirmar()

                                print("\n¡Compra realizada correctamente!")

                                for compra in compras_realizadas:
                                    id_concierto = compra["concierto"].id_concierto

                                    ingresos_por_concierto[id_concierto] = (
                                        ingresos_por_concierto.get(id_concierto, 0) + compra["total"]
)
                                    factura = Factura(
                                        f"F-{numero_factura:03d}",
                                        compra["cliente"],
                                        date.today(),
                                        compra["concierto"],
                                        compra["normales"],
                                        compra["vip"],
                                        str(compra["descuento"]),
                                        compra["total"]
                                    )

                                    registro_facturas.agregar_factura(factura)

                                    print("\nFactura generada:")
                                    print(factura)

                                    print("\nSeleccione el formato de la factura:")
                                    print("1. CSV")
                                    print("2. JSON")

                                    while True:
                                        formato = input("Seleccione una opción: ")

                                        if formato == "1":
                                            exportador = ExportadorCSV()
                                            extension = "csv"
                                            break

                                        elif formato == "2":
                                            exportador = ExportadorJSON()
                                            extension = "json"
                                            break

                                        else:
                                            print("Opción inválida. Seleccione 1 o 2.")

                                    nombre_archivo = input(
                                        "Ingrese el nombre del archivo (sin extensión): "
                                    ).strip()

                                    if nombre_archivo == "":
                                        nombre_archivo = f"factura_{factura.numero_factura}"

                                    ruta = f"datos/{nombre_archivo}.{extension}"

                                    try:
                                        exportador.exportar(factura, ruta)
                                        print(f"Factura exportada correctamente: {ruta}")

                                    except ErrorExportacionFactura as error:
                                        print("\nNo se pudo exportar la factura:")
                                        print(error)

                                    numero_factura += 1

                            except CompraInvalidaError as error:
                                print("\nNo se pudo completar la compra:")
                                print(error)

                        else:
                            print("\nCompra cancelada. El carrito se mantiene.")


                else:
                    print("\nOpción inválida. Intente nuevamente.")

        elif opcion == "3":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")


if __name__ == "__main__":
    iniciar_programa()
