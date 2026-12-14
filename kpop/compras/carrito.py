"""
Módulo: carrito.py
Parte B - Compras
Autor: Valentina Perez
Descripción: carrito de compras del cliente: agregar y eliminar entradas,
mostrar el contenido, calcular el total y confirmar la compra.
"""

from kpop.compras.validador import ValidadorCompra
from kpop.modelos.entrada import EntradaFactory  # NUEVO
from kpop.compras.descuentos import elegir_descuento
from kpop.excepciones import CompraInvalidaError


class Carrito:
    """Guarda las entradas que un cliente quiere comprar, agrupadas por concierto."""

    def __init__(self, cliente, historial):
        self.__cliente = cliente
        self.__historial = historial  # el mismo diccionario que usa el procesador
        self.__items = {}  # id_concierto -> {"concierto": ..., "normales": ..., "vip": ..., "entradas": [...]}
        self.__validador = ValidadorCompra()

    @property
    def cliente(self):
        return self.__cliente

    @property
    def esta_vacio(self):
        return len(self.__items) == 0

    def _convertir_cantidades(self, normales, vip):
        # lo que escribe el cliente en el menú llega como texto, hay que pasarlo a entero
        try:
            normales = int(normales)
            vip = int(vip)
        except ValueError:  # escribió algo como "dos"
            raise CompraInvalidaError("La cantidad debe ser un número entero")
        if normales < 0 or vip < 0:
            raise CompraInvalidaError("La cantidad no puede ser negativa")
        if normales + vip == 0:
            raise CompraInvalidaError("Debe indicar al menos una entrada")
        return normales, vip

    # NUEVO: todo este método
    def _crear_entradas(self, concierto, normales, vip):
        # usa la fábrica de la parte A para crear un objeto Entrada por cada entrada del carrito
        entradas = []
        for _ in range(normales):
            entradas.append(EntradaFactory.crear_entrada("NORMAL", concierto))
        for _ in range(vip):
            entradas.append(EntradaFactory.crear_entrada("VIP", concierto))
        return entradas

    def agregar(self, id_concierto, normales, vip):
        normales, vip = self._convertir_cantidades(normales, vip)
        item = self.__items.get(id_concierto)
        if item is not None:  # si el concierto ya estaba en el carrito, se suman
            normales += item["normales"]
            vip += item["vip"]
        compra = {
            "id_concierto": id_concierto,
            "cantidad_normal": normales,
            "cantidad_vip": vip,
            "cliente": self.__cliente,
        }
        # mismas 7 reglas que las compras del archivo (límite y stock con el total del carrito)
        cliente, concierto, normales, vip = self.__validador.validar(compra, self.__historial)
        self.__items[id_concierto] = {  # NUEVO: ahora también guarda las entradas
            "concierto": concierto,
            "normales": normales,
            "vip": vip,
            "entradas": self._crear_entradas(concierto, normales, vip),
        }

    def eliminar(self, id_concierto, normales, vip):
        item = self.__items.get(id_concierto)
        if item is None:
            raise CompraInvalidaError("Ese concierto no está en el carrito")
        normales, vip = self._convertir_cantidades(normales, vip)
        if normales > item["normales"] or vip > item["vip"]:
            raise CompraInvalidaError("No puede eliminar más entradas de las que tiene en el carrito")
        item["normales"] -= normales
        item["vip"] -= vip
        if item["normales"] + item["vip"] == 0:  # si ya no quedan entradas, se quita el concierto
            del self.__items[id_concierto]
        else:  # NUEVO: si quedan, se vuelven a crear las entradas con las cantidades nuevas
            item["entradas"] = self._crear_entradas(item["concierto"], item["normales"], item["vip"])

    def _calcular(self, item):
        concierto = item["concierto"]
        subtotal = item["normales"] * concierto.precio_normal + item["vip"] * concierto.precio_vip
        descuento, total = elegir_descuento(subtotal, item["normales"] + item["vip"], concierto)
        return subtotal, descuento, total

    @property
    def total(self):
        suma = 0
        for item in self.__items.values():
            subtotal, descuento, total = self._calcular(item)
            suma += total
        return suma

    def mostrar(self):
        if self.esta_vacio:
            print("El carrito está vacío")
            return
        print(f"Carrito de {self.__cliente}:")
        for id_concierto, item in self.__items.items():
            subtotal, descuento, total = self._calcular(item)
            print(f"  - {id_concierto} {item['concierto'].nombre} | {item['normales']} normales, "
                  f"{item['vip']} VIP | Subtotal: {subtotal:.2f} | {descuento} | Total: {total:.2f}")
            # NUEVO: se le piden los beneficios a cada entrada sin preguntar de qué tipo es
            # (polimorfismo): la VIP devuelve sus beneficios y la normal una tupla vacía
            beneficios = []
            for entrada in item["entradas"]:
                for beneficio in entrada.beneficios:
                    if beneficio not in beneficios:  # para no repetirlos si hay varias VIP
                        beneficios.append(beneficio)
            if beneficios:
                print(f"      Beneficios: {', '.join(beneficios)}")
        print(f"Total a pagar: {self.total:.2f}")

    def confirmar(self):
        """Vende todo lo del carrito y devuelve las compras, con el mismo formato que
        las aceptadas del procesador, para que se generen las facturas."""
        if self.esta_vacio:
            raise CompraInvalidaError("El carrito está vacío")
        # se vuelve a validar todo antes de vender, por si el stock cambió mientras tanto
        for id_concierto, item in self.__items.items():
            compra = {
                "id_concierto": id_concierto,
                "cantidad_normal": item["normales"],
                "cantidad_vip": item["vip"],
                "cliente": self.__cliente,
            }
            self.__validador.validar(compra, self.__historial)
        compras = []
        for id_concierto, item in self.__items.items():
            concierto = item["concierto"]
            concierto.vender(item["normales"], item["vip"])
            clave = (self.__cliente, id_concierto)
            self.__historial[clave] = self.__historial.get(clave, 0) + item["normales"] + item["vip"]
            subtotal, descuento, total = self._calcular(item)
            compras.append({
                "cliente": self.__cliente,
                "concierto": concierto,
                "normales": item["normales"],
                "vip": item["vip"],
                "subtotal": subtotal,
                "descuento": descuento,
                "total": total,
            })
        self.__items = {}  # se vacía el carrito después de comprar
        return compras

    def __str__(self):
        return f"Carrito de {self.__cliente}: {len(self.__items)} concierto(s), total {self.total:.2f}"

    def __repr__(self):
        return f"Carrito('{self.__cliente}')"
