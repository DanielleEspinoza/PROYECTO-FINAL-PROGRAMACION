"""
Módulo: factura.py
Parte C - Facturación - Sebastian Cortes
Descripción: clase que representa una factura de compra de entradas.
"""

class Factura:

    def __init__(self, numero_factura, nombre_cliente, fecha_compra,
                 concierto, cantidad_normal, cantidad_vip,
                 descuento_aplicado, total_pagar):

        self.__numero_factura = numero_factura
        self.__nombre_cliente = nombre_cliente
        self.__fecha_compra = fecha_compra
        self.__concierto = concierto
        self.__cantidad_normal = cantidad_normal
        self.__cantidad_vip = cantidad_vip
        self.__descuento_aplicado = descuento_aplicado
        self.__total_pagar = total_pagar

    @property
    def numero_factura(self):
        return self.__numero_factura

    @property
    def nombre_cliente(self):
        return self.__nombre_cliente

    @property
    def fecha_compra(self):
        return self.__fecha_compra

    @property
    def concierto(self):
        return self.__concierto

    @property
    def cantidad_normal(self):
        return self.__cantidad_normal

    @property
    def cantidad_vip(self):
        return self.__cantidad_vip

    @property
    def descuento_aplicado(self):
        return self.__descuento_aplicado

    @property
    def total_pagar(self):
        return self.__total_pagar

    @property
    def precio_normal(self):
        return self.__concierto.precio_normal

    @property
    def precio_vip(self):
        return self.__concierto.precio_vip

    @property
    def subtotal(self):
        normal = self.cantidad_normal * self.precio_normal
        vip = self.cantidad_vip * self.precio_vip
        return normal + vip

    def __str__(self):
        return (f"Factura N. {self.numero_factura}\n"
                f"Cliente: {self.nombre_cliente}\n"
                f"Concierto: {self.concierto.nombre}\n"
                f"Artista: {self.concierto.artista}\n"
                f"Fecha del concierto: {self.concierto.fecha}\n"
                f"Lugar: {self.concierto.lugar}\n"
                f"Entradas normales: {self.cantidad_normal}\n"
                f"Entradas VIP: {self.cantidad_vip}\n"
                f"Subtotal: ${self.subtotal:.2f}\n"
                f"Descuento: {self.descuento_aplicado}\n"
                f"Total a pagar: ${self.total_pagar:.2f}")

    def __repr__(self):
        return f"Factura('{self.numero_factura}', '{self.nombre_cliente}')"
