Módulo: descuentos.py
Parte B - Compra
Autora: Valentina Perez
Descripción: clases de descuento que se aplican a una compra.

from datetime import date


class Descuento:
    """Clase base de los descuentos. Todas las estrategias heredan de esta."""

    def aplicar(self, subtotal, cantidad, concierto):
        raise NotImplementedError("Cada descuento debe definir su propio aplicar")


class SinDescuento(Descuento):
    """Estrategia que no aplica ningún descuento: se paga el subtotal completo."""

    def aplicar(self, subtotal, cantidad, concierto):
        return subtotal

    def __str__(self):
        return "Sin descuento"

    def __repr__(self):
        return "SinDescuento()"


class DescuentoGrupo(Descuento):
    """Aplica un 5% de descuento a compras de 4 o más entradas."""

    def aplicar(self, subtotal, cantidad, concierto):
        if cantidad >= 4:
            return subtotal * 0.95
        return subtotal

    def __str__(self):
        return "Descuento de grupo (5%)"

    def __repr__(self):
        return "DescuentoGrupo()"


class DescuentoPreventa(Descuento):
    """Aplica un 10% de descuento si faltan más de 90 días para el concierto."""

    def aplicar(self, subtotal, cantidad, concierto):
        dias_faltantes = (concierto.fecha - date.today()).days
        if dias_faltantes > 90:
            return subtotal * 0.90
        return subtotal

    def __str__(self):
        return "Descuento de preventa (10%)"

    def __repr__(self):
        return "DescuentoPreventa()"
