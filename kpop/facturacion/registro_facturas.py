"""
Módulo: registro_facturas.py
Parte C - Facturación - Sebastian Cortes
Descripción: almacena y permite consultar las facturas generadas.
"""


class RegistroFacturas:

    def __init__(self):
        self.__facturas = []

    def agregar_factura(self, factura):
        """Agrega una factura al registro."""

        for factura_guardada in self.__facturas:
            if str(factura_guardada.numero_factura) == str(factura.numero_factura):
                return False

        self.__facturas.append(factura)
        return True

    def buscar_factura(self, numero_factura):
        """Busca una factura por número."""

        for factura in self.__facturas:
            if str(factura.numero_factura) == str(numero_factura):
                return factura

        return None