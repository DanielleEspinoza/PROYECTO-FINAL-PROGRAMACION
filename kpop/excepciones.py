"""
Módulo: excepciones.py
Autores: Danielle Espinoza (parte A), Valentina Perez (parte B), Sebastian Cortes (parte C)
Descripción: excepciones del sistema.
"""

# Excepciones de la parte A, Danielle Espinoza
class TipoEntradaInvalidoError(Exception):
    """Cuando la fábrica recibe un tipo que no es NORMAL ni VIP. Entonces reemplaza el ValueError"""
    pass

class ConciertoInvalidoError(Exception):
    """Cuando una fila del CSV tiene datos malos: campo vacío, precio negativo,
    fecha mal escrita, texto en un número. La usa el validador al cargar conciertos"""
    pass

class IdDuplicadoError(Exception):
    """Cuando se intenta agregar un concierto con un id que ya existe en la cartelera.
    La usa la cartelera al agregar conciertos"""
    pass

# Excepción de la parte C
class ErrorExportacionFactura(Exception):
    """Cuando ocurre un error al guardar una factura."""
    pass

#Excepciones de la parte B 
class CompraInvalidaError(Exception):
    """Se lanza cuando una compra no cumple alguna de las reglas de validación.
    El mensaje indica cuál regla falló."""
    pass
