"""
Módulo: concierto.py
Parte A - Conciertos
Autora: Danielle Espinoza
Descripción: clase concierto, representa un evento de la cartelera
"""

from datetime import date 

class Concierto: 
    """ Clase que representa un concierto en la cartelera """
    def __init__(self, id_concierto, nombre, artista, fecha, lugar, entradas_normales, entradas_vip, precio_normal, precio_vip):
        self.__id_concierto = id_concierto
        self.__nombre = nombre
        self.__artista = artista
        self.__fecha = fecha
        self.__lugar = lugar
        self.__entradas_normales = entradas_normales
        self.__entradas_vip = entradas_vip
        self.__precio_normal = precio_normal
        self.__precio_vip = precio_vip
        # contadores de entradas vendidas, empiezan en 0 porque al crear el concierto
        # no se ha vendido nada; se usan para el reporte de ventas (parte C, Sebastian)
        self.__vendidas_normales = 0
        self.__vendidas_vip = 0

    @property # permite leerlo desde afuera (concierto.id_concierto) sin poder modificarlo
    def id_concierto(self):
        return self.__id_concierto
    
    @property # permite leerlo desde afuera (concierto.nombre) sin poder modificarlo
    def nombre(self):
        return self.__nombre

    @property # permite leerlo desde afuera (concierto.artista) sin poder modificarlo
    def artista(self):
        return self.__artista

    @property # permite leerlo desde afuera (concierto.fecha) sin poder modificarlo
    def fecha(self):
        return self.__fecha

    @property # permite leerlo desde afuera (concierto.lugar) sin poder modificarlo
    def lugar(self):
        return self.__lugar

    @property # permite leerlo desde afuera (concierto.entradas_normales) sin poder modificarlo
    def entradas_normales(self):
        return self.__entradas_normales

    @property # permite leerlo desde afuera (concierto.entradas_vip) sin poder modificarlo
    def entradas_vip(self):
        return self.__entradas_vip

    @property # permite leerlo desde afuera (concierto.precio_normal) sin poder modificarlo
    def precio_normal(self):
        return self.__precio_normal

    @property # permite leerlo desde afuera (concierto.precio_vip) sin poder modificarlo
    def precio_vip(self):
        return self.__precio_vip

    @property # permite leerlo desde afuera (concierto.vendidas_normales) sin poder modificarlo
    def vendidas_normales(self):
        return self.__vendidas_normales

    @property # permite leerlo desde afuera (concierto.vendidas_vip) sin poder modificarlo
    def vendidas_vip(self):
        return self.__vendidas_vip

    def ya_paso(self):  # devuelve True si el concierto ya paso
        return date.today() > self.__fecha

    def hay_stock(self, normales, vip): # devuelve True si alcanzan las entradas para lo que se pide
        return self.__entradas_normales >= normales and self.__entradas_vip >= vip

    def vender(self, normales, vip):
        """Resta las entradas vendidas del stock y las suma a los contadores
         de entradas vendidas, para que el reporte de ventas sepa cuántas se vendieron"""
         
        self.__entradas_normales -= normales # resta las entradas normales vendidas
        self.__vendidas_normales += normales # suma las entradas normales vendidas
        self.__entradas_vip -= vip # resta las entradas VIP vendidas
        self.__vendidas_vip += vip # suma las entradas VIP vendidas

    def __str__(self): # permite imprimir el concierto como se ve en la cartelera
        return (f"{self.__id_concierto} | {self.__nombre} | {self.__artista} | {self.__fecha} | {self.__lugar} | "
            f"Entradas Normales: {self.__entradas_normales} (${self.__precio_normal}) | "
            f"Entradas VIP: {self.__entradas_vip} (${self.__precio_vip})")

    def __repr__(self): # muestra el concierto de forma corta, para programadores
        return f"Concierto('{self.__id_concierto}')"

    def __eq__(self, other): # permite comparar dos conciertos
        if not isinstance(other, Concierto):
            return False
        return self.__id_concierto == other.__id_concierto

    def __lt__ (self, other): # permite ordenar los conciertos por fecha
        if not isinstance(other, Concierto):
            return NotImplemented
        return self.__fecha < other.__fecha
        