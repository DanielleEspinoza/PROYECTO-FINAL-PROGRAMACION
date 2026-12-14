"""
Módulo: validador.py
Parte A - Conciertos
Autora: Danielle Espinoza
Descripción: Funciones para validar, convertir una fila del CSV en un Concierto y y el adaptador de filas a conciertos
"""

from datetime import datetime 
from kpop.modelos.concierto import Concierto
from kpop.excepciones import ConciertoInvalidoError

CAMPOS = ("id_concierto", "nombre", "artista", "fecha", "lugar", "entradas_normales", "entradas_vip", "precio_normal", "precio_vip")

def validar_fila(fila): # revisa una fila del CSV y la convierte en un Concierto, si algo esta mal da error
    for campo in CAMPOS: # recorre los 9 nombres de columna
        valor = fila.get(campo) # obtiene el texto de esa columna en la fila
        if not valor or not valor.strip(): # si no existe o esta vacio (o solo espacios)
            raise ConciertoInvalidoError(f"El campo {campo} no puede estar vacio") # da error
    fecha = convertir_fecha(fila["fecha"]) # convierte el texto de la fecha a date
    entradas_normales = convertir_entero(fila["entradas_normales"], "entradas_normales") # convierte el texto a entero y revisa que no sea negativo
    entradas_vip = convertir_entero(fila["entradas_vip"], "entradas_vip") # convierte el texto a entero y revisa que no sea negativo
    precio_normal = convertir_precio(fila["precio_normal"], "precio_normal") # convierte el texto a decimal y revisa que sea mayor a cero
    precio_vip = convertir_precio(fila["precio_vip"], "precio_vip") # convierte el texto a decimal y revisa que sea mayor a cero
    # si paso todas las revisiones, crea y devuelve el concierto con los datos ya convertidos
    return Concierto(fila["id_concierto"], fila["nombre"], fila["artista"], fecha, fila["lugar"], entradas_normales, entradas_vip, precio_normal, precio_vip)


def convertir_fecha(texto): # convierte el texto de la fecha a tipo date
    try:
        # intenta leer el texto con el formato AAAA-MM-DD (año-mes-dia)
        return datetime.strptime(texto, "%Y-%m-%d").date()
    except ValueError: # si el texto no cumple el formato da ValueError
        raise ConciertoInvalidoError(f"La fecha {texto} no es valida") # lo cambiamos por nuestro error

def convertir_entero(texto, campo): # convierte el texto a numero entero y revisa que no sea negativo
    try:
        numero = int(texto) # intenta convertir el texto a entero y lo guarda
    except ValueError: # si el texto no es un numero (ej: "cuatro mil") da ValueError
        raise ConciertoInvalidoError(f"El campo {campo} debe ser un numero entero")
    if numero < 0: # si se pudo convertir pero es negativo (ej: -5)
        raise ConciertoInvalidoError(f"El campo {campo} no puede ser negativo")
    return numero # si paso las dos revisiones, devuelve el numero

def convertir_precio(texto, campo): # convierte el texto a numero decimal y revisa que sea mayor a cero
    try:
        numero = float(texto) # intenta convertir el texto a decimal y lo guarda
    except ValueError: # si el texto no es un numero (ej: "cuatro mil") da ValueError
        raise ConciertoInvalidoError(f"El campo {campo} debe ser un numero decimal")
    if numero <= 0: # si es negativo o cero (ej: -70)
        raise ConciertoInvalidoError(f"El campo {campo} debe ser mayor a cero")
    return numero # si paso las dos revisiones, devuelve el numero

class AdaptadorFilaConcierto:
    """Adapta una fila del CSV (diccionario de textos) a un objeto Concierto"""

    def __init__(self, fila):
        self.__fila = fila # guarda la fila tal como viene de afuera

    def obtener_concierto(self): # devuelve la fila ya convertida en Concierto
        return validar_fila(self.__fila)


