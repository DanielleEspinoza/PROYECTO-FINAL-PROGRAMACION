"""
Módulo: entrada.py
Parte A - Conciertos
Autora: Danielle Espinoza
Descripción: clases Entrada, EntradaNormal y EntradaVIP, y la fábrica de entradas.
"""

from abc import ABC, abstractmethod
from kpop.excepciones import TipoEntradaInvalidoError

class Entrada(ABC):
    """Clase abstracta para las entradas, que impide crear una
    entrada generica o sea sin especificar el tipo de entrada"""

    def __init__(self, concierto):
        self.__concierto = concierto

    @property  # permite leerlo desde afuera (entrada.concierto) sin poder modificarlo
    def concierto(self):
        return self.__concierto

    # en los abstract methods de abajo se define lo que las clases hijas estan obligadas
    # a llevar en sus propiedades, y si una hija olvida alguno de los abstract methods da error
    @property
    @abstractmethod
    def precio(self):
        pass

    @property
    @abstractmethod
    def tipo(self):
        pass

    @property
    @abstractmethod
    def beneficios(self):
        pass

    def __str__(self): # permite imprimir la entrada y que se lea como un string
        return f"{self.concierto.nombre} ${self.precio} {self.tipo}"

# ------------------------------------------------------------------------------------------------------------------------------------------------

class EntradaNormal(Entrada): 
    """Clase hija para las entradas normales"""
    
    def __init__(self, concierto):
        super().__init__(concierto) # super() llama al constructor de la clase padre

    @property # permite leerlo desde afuera
    def precio(self):
        return self.concierto.precio_normal

    @property
    def tipo(self):
        return "NORMAL"

    @property # permite leerlo desde afuera, la normal no tiene beneficios
    def beneficios(self):
        return ()
    
    # Se borra el __str__ porque ya lo hereda de la clase padre.
    # El padre sabe qué mostrar porque usa self.precio y self.tipo,
    # y como self es una EntradaNormal, responden las versiones de esta clase.
    # El padre pone el formato y cada hija rellena sus propios datos:
    # aquí se aplica el polimorfismo.

# ------------------------------------------------------------------------------------------------------------------------------------------------

class EntradaVIP(Entrada):
    """Clase hija para las entradas VIP"""

    BENEFICIOS = ("acceso a la zona VIP", "lightstick", "photocards", "camisetas personalizadas")

    def __init__(self, concierto):
        super().__init__(concierto) 

    @property # permite leerlo desde afuera
    def precio(self):
        return self.concierto.precio_vip

    @property
    def tipo(self):
        return "VIP"

    @property
    def beneficios(self):
        return self.BENEFICIOS

    def __str__(self): # toma el string de la clase padre y le agrega los beneficios
        return super().__str__() + " | Beneficios: " + ", ".join(self.beneficios)
    
# ------------------------------------------------------------------------------------------------------------------------------------------------

class EntradaFactory:
    """Clase concreta para la fabrica de entradas, aqui se decide
    que tipo de entrada crear segun lo que pida el usuario"""

    @staticmethod # no necesita self, se llama directo: EntradaFactory.crear_entrada(...)
    def crear_entrada(tipo, concierto):
        # tipo: si la entrada es normal o VIP; concierto: el concierto que el usuario quiere
        tipo = tipo.upper() # pasa el tipo a mayuscula para que "vip", "Vip" o "VIP" se reconozcan igual
        if tipo == "NORMAL":
            return EntradaNormal(concierto)
        elif tipo == "VIP":
            return EntradaVIP(concierto)
        else: # si no es ninguna de las dos, da error
            raise TipoEntradaInvalidoError("Entrada no reconocida")