from abc import ABC, abstractmethod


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

    def __str__(self): # permite imprimir la entrada y que se lea como un string
        return f"{self.concierto} {self.precio} {self.tipo}"
    