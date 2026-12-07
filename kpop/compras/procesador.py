
"""
Módulo: procesador.py
Parte B - Compras
Autor: Valentina Perez
Descripción: procesa las compras de un archivo JSON, las valida y guarda el resumen.
"""

import json
import errno
from kpop.compras.validador import ValidadorCompra
from kpop.compras.descuentos import SinDescuento, DescuentoGrupo, DescuentoPreventa
from kpop.excepciones import CompraInvalidaError


class ProcesadorCompras:
    """Lee las compras de un archivo, las valida una por una y arma el resumen."""

    def __init__(self):
        self.__validador = ValidadorCompra()
        self.__historial = {}    # (cliente, id_concierto) -> entradas ya compradas
        self.__aceptadas = []    # compras que pasaron todas las reglas
        self.__rechazadas = []   # tuplas (compra, motivo) de las que no pasaron

    @property  # Sebastián las usa para generar las facturas
    def aceptadas(self):
        return list(self.__aceptadas)  # una copia, para que no modifiquen la original

    @property
    def rechazadas(self):
        return list(self.__rechazadas)

    def _leer_compras(self, ruta):
        try:
            with open(ruta, encoding="utf-8") as archivo:
                return json.load(archivo)
        except OSError as e:
            if e.errno == errno.ENOENT:  # el archivo no existe
                print(f"No se encontró el archivo: {ruta}")
            elif e.errno == errno.EACCES:  # no hay permiso
                print(f"No hay permiso para abrir el archivo: {ruta}")
            else:
                print(f"Error al abrir el archivo: {e}")
        except json.JSONDecodeError:
            print(f"El archivo {ruta} no es un JSON válido")
        return []  # si algo falló, no hay compras que procesar

    def _calcular_total(self, concierto, normales, vip):
        subtotal = normales * concierto.precio_normal + vip * concierto.precio_vip
        cantidad = normales + vip
        estrategias = [SinDescuento(), DescuentoGrupo(), DescuentoPreventa()]
        mejor = estrategias[0]
        mejor_total = mejor.aplicar(subtotal, cantidad, concierto)
        for estrategia in estrategias:
            total = estrategia.aplicar(subtotal, cantidad, concierto)  # polimorfismo
            if total < mejor_total:
                mejor = estrategia
                mejor_total = total
        return subtotal, mejor, mejor_total

    def procesar(self, ruta):
        compras = self._leer_compras(ruta)
        for compra in compras:  # en el orden del archivo
            try:
                cliente, concierto, normales, vip = self.__validador.validar(compra, self.__historial)
                concierto.vender(normales, vip)  # solo se vende si pasó todas las reglas
                clave = (cliente, concierto.id_concierto)
                self.__historial[clave] = self.__historial.get(clave, 0) + normales + vip
                subtotal, descuento, total = self._calcular_total(concierto, normales, vip)
                self.__aceptadas.append({
                    "cliente": cliente,
                    "concierto": concierto,
                    "normales": normales,
                    "vip": vip,
                    "subtotal": subtotal,
                    "descuento": descuento,
                    "total": total,
                })
            except CompraInvalidaError as e:
                self.__rechazadas.append((compra, str(e)))  # guarda la compra y el motivo

    def mostrar_resumen(self):
        print(f"Compras aceptadas: {len(self.__aceptadas)}")
        for a in self.__aceptadas:
            print(f"  - {a['cliente']} | {a['concierto'].id_concierto} | "
                  f"{a['normales']} normales, {a['vip']} VIP | {a['descuento']} | Total: {a['total']:.2f}")
        print(f"Compras rechazadas: {len(self.__rechazadas)}")
        for compra, motivo in self.__rechazadas:  # desempaca cada tupla (compra, motivo)
            print(f"  - {compra.get('cliente')} | {compra.get('id_concierto')}: {motivo}")

    def guardar_resumen(self, ruta):
        # los objetos Concierto y Descuento no se pueden guardar en JSON,
        # así que se guardan como texto (el id y el nombre del descuento)
        resumen = {
            "aceptadas": [
                {
                    "cliente": a["cliente"],
                    "id_concierto": a["concierto"].id_concierto,
                    "normales": a["normales"],
                    "vip": a["vip"],
                    "subtotal": a["subtotal"],
                    "descuento": str(a["descuento"]),
                    "total": round(a["total"], 2),
                }
                for a in self.__aceptadas
            ],
            "rechazadas": [
                {"compra": compra, "motivo": motivo}
                for compra, motivo in self.__rechazadas
            ],
        }
        try:
            with open(ruta, "w", encoding="utf-8") as archivo:
                json.dump(resumen, archivo, ensure_ascii=False, indent=4)  # ensure_ascii=False guarda bien el coreano
        except OSError as e:
            if e.errno == errno.ENOENT:  # la carpeta de destino no existe
                print(f"No existe la carpeta para guardar: {ruta}")
            elif e.errno == errno.EACCES:  # no hay permiso
                print(f"No hay permiso para guardar en: {ruta}")
            else:
                print(f"Error al guardar el archivo: {e}")
            return False
        print(f"Resumen guardado en {ruta}")
        return True

    def __str__(self):
        return f"Procesador de compras: {len(self.__aceptadas)} aceptadas, {len(self.__rechazadas)} rechazadas"

    def __repr__(self):
        return "ProcesadorCompras()"
