"""
Módulo: validador.py
Parte B - Compras
Autor: Valentina Perez
Descripción: valida que una compra cumpla las reglas de la sección 5.
"""

from kpop.modelos.cartelera import Cartelera
from kpop.excepciones import CompraInvalidaError

LIMITE_POR_CLIENTE = 5  

class ValidadorCompra:
    """Revisa una compra y lanza CompraInvalidaError si no cumple alguna regla."""

    def __init__(self):
        self.__cartelera = Cartelera() 
    def _validar_cliente(self, compra):
        cliente = compra.get("cliente")  
        if cliente is None or str(cliente).strip() == "": 
            raise CompraInvalidaError("El nombre del cliente está vacío o falta")
        return str(cliente).strip()

    def _validar_concierto(self, compra):
        id_concierto = compra.get("id_concierto")
        concierto = self.__cartelera.buscar_concierto(id_concierto)
        if concierto is None:  
            raise CompraInvalidaError("El concierto no existe")
        if concierto.ya_paso():  
            raise CompraInvalidaError("El concierto ya pasó")
        return concierto

    def _validar_cantidad(self, valor):
        if not isinstance(valor, int):  
            raise CompraInvalidaError("La cantidad debe ser un número entero")
        if valor < 0:  
            raise CompraInvalidaError("La cantidad no puede ser negativa")
        return valor

    def _validar_cantidades(self, compra):
        normales = self._validar_cantidad(compra.get("cantidad_normal"))
        vip = self._validar_cantidad(compra.get("cantidad_vip"))
        if normales + vip == 0:  
            raise CompraInvalidaError("Debe comprar al menos una entrada")
        return normales, vip

    def _validar_stock(self, concierto, normales, vip):
        if not concierto.hay_stock(normales, vip):  
            raise CompraInvalidaError("No hay suficientes entradas disponibles")

    def _validar_limite(self, cliente, concierto, normales, vip, historial):
        ya_compradas = historial.get((cliente, concierto.id_concierto), 0)  
        if ya_compradas + normales + vip > LIMITE_POR_CLIENTE:  
            raise CompraInvalidaError("El cliente superaría el límite de 5 entradas")

    def validar(self, compra, historial):
        """Revisa todas las reglas en orden. Si alguna falla lanza CompraInvalidaError.
        Si todas pasan, devuelve el cliente, el concierto y las cantidades."""
        cliente = self._validar_cliente(compra)
        concierto = self._validar_concierto(compra)
        normales, vip = self._validar_cantidades(compra)
        self._validar_limite(cliente, concierto, normales, vip, historial)
        self._validar_stock(concierto, normales, vip)
        return cliente, concierto, normales, vip

    def __str__(self):
        return f"Validador de compras (límite de {LIMITE_POR_CLIENTE} entradas por cliente)"

    def __repr__(self):
        return "ValidadorCompra()"
