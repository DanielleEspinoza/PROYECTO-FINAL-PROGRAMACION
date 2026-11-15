"""
Módulo: cartelera.py
Parte A - Conciertos
Autora: Danielle Espinoza
Descripción: clase Cartelera, representa la cartelera de conciertos
"""

from kpop.excepciones import IdDuplicadoError # importa la clase IdDuplicadoError para ids duplicados

class Cartelera:
    
    """Clase que representa la cartelera de conciertos. Usa el patron Singleton
    para que exista una sola en todo el programa: la primera vez que se llama
    se crea y se guarda en _instancia, las demas veces devuelve la misma.
    Asi el administrador, el cliente y los reportes trabajan con los mismos conciertos"""
        
    _instancia = None # guarda la unica cartelera que va a existir

    def __new__(cls):
        if cls._instancia is None: # si aun no existe la crea
            # super() llama a object, la clase padre de todas en Python, que es la que
            # crea el objeto vacio en memoria; aqui solo le agregamos la regla de que sea unico
            cls._instancia = super().__new__(cls)
            cls._instancia.__conciertos = {} # diccionario de conciertos: clave = id, valor = objeto Concierto
        return cls._instancia # devuelve la cartelera existente

    def agregar_concierto(self, concierto): # agrega un concierto a la cartelera
        if concierto.id_concierto in self.__conciertos: # si el id ya existe en la cartelera
            raise IdDuplicadoError(f"El id {concierto.id_concierto} ya existe") # da error
        self.__conciertos[concierto.id_concierto] = concierto # agrega el concierto

    def buscar_concierto(self, id_concierto):# busca un concierto por id, devuelve None si no existe.
        return self.__conciertos.get(id_concierto) 

    def listar_conciertos(self): # devuelve una lista con todos los conciertos
        return list(self.__conciertos.values())

    
        