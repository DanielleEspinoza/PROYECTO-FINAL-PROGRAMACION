
"""
Módulo: exportadores.py
Parte C - Facturación - Sebastian Cortes
Descripción: Exporta facturas a CSV y JSON
"""

import csv
import json
import errno

from ..excepciones import ErrorExportacionFactura

def obtener_mensaje_error(error, nombre_archivo):
    """Da el error ocurrido al guardar un archivo."""

    if error.errno == errno.ENOENT:
        mensaje = "La carpeta indicada no existe."

    elif error.errno == errno.EACCES:
        mensaje = "No hay permisos para escribir el archivo."

    elif error.errno == errno.EISDIR:
        mensaje = "El nombre indicado corresponde a una carpeta."

    elif error.errno == errno.EPERM:
        mensaje = "La operación no está permitida."

    else:
        mensaje = "Ocurrió un error al guardar el archivo."

    return (f"{mensaje} Archivo: {nombre_archivo}. "
            f"Código errno: {error.errno}")

class ExportadorFactura:
    """Clase padre para los exportadores"""

    def exportar(self, factura, nombre_archivo):
        raise NotImplementedError(
            "Para las clases hijas."
        )



class ExportadorCSV(ExportadorFactura):
    """Exporta una factura a formato CSV."""

    def exportar(self, factura, nombre_archivo):

        datos = {
            "numero_factura": factura.numero_factura,
            "nombre_cliente": factura.nombre_cliente,
            "fecha_compra": str(factura.fecha_compra),
            "concierto": factura.concierto.nombre,
            "artista": factura.concierto.artista,
            "fecha_concierto": str(factura.concierto.fecha),
            "lugar": factura.concierto.lugar,
            "cantidad_normal": factura.cantidad_normal,
            "precio_normal": factura.precio_normal,
            "cantidad_vip": factura.cantidad_vip,
            "precio_vip": factura.precio_vip,
            "subtotal": factura.subtotal,
            "descuento": factura.descuento_aplicado,
            "total_pagar": factura.total_pagar
        }

        try:
            with open(nombre_archivo, "w", newline="", encoding="utf-8") as archivo:
                escritor = csv.DictWriter(
                    archivo,
                    fieldnames=datos.keys()
                )

                escritor.writeheader()
                escritor.writerow(datos)

        except OSError as error:
            mensaje = obtener_mensaje_error(error, nombre_archivo)
            raise ErrorExportacionFactura(mensaje) from error


class ExportadorJSON(ExportadorFactura):
    """Exporta una factura a formato JSON."""

    def exportar(self, factura, nombre_archivo):

        datos = {
            "numero_factura": factura.numero_factura,
            "nombre_cliente": factura.nombre_cliente,
            "fecha_compra": str(factura.fecha_compra),
            "concierto": factura.concierto.nombre,
            "artista": factura.concierto.artista,
            "fecha_concierto": str(factura.concierto.fecha),
            "lugar": factura.concierto.lugar,
            "cantidad_normal": factura.cantidad_normal,
            "precio_normal": factura.precio_normal,
            "cantidad_vip": factura.cantidad_vip,
            "precio_vip": factura.precio_vip,
            "subtotal": factura.subtotal,
            "descuento": factura.descuento_aplicado,
            "total_pagar": factura.total_pagar
        }

        try:
            with open(nombre_archivo, "w", encoding="utf-8") as archivo:
                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

        except OSError as error:
            mensaje = obtener_mensaje_error(error, nombre_archivo)
            raise ErrorExportacionFactura(mensaje) from error
