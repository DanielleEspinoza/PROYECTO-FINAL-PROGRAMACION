"""
Módulo: cartelera.py
Parte A - Conciertos
Autora: Danielle Espinoza
Descripción: clase Cartelera, representa la cartelera de conciertos
"""

import csv
import errno
from kpop.modelos.validador import validar_fila
from kpop.excepciones import IdDuplicadoError, ConciertoInvalidoError # excepciones para ids repetidos y filas invalidas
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

    def cargar_csv(self, ruta): # carga los conciertos de un CSV en la cartelera
        cargados = 0 # contador de conciertos cargados
        rechazados = [] # lista de tuplas (id, motivo) de los conciertos rechazados
        try: # try grande: problemas con el ARCHIVO
            with open(ruta, encoding="utf-8", newline="") as archivo:
                lector = csv.DictReader(archivo) # crea un lector de CSV, cada fila es un diccionario
                for fila in lector: # recorre el CSV
                    try: # try chico: problemas con UNA FILA, si falla sigue con la siguiente
                        concierto = validar_fila(fila) # valida y convierte la fila en un concierto
                        self.agregar_concierto(concierto) # agrega el concierto a la cartelera
                        cargados += 1 # aumenta el contador de cargados
                    except (ConciertoInvalidoError, IdDuplicadoError) as e: # datos malos o id repetido
                        rechazados.append((fila.get("id_concierto"), str(e))) # guarda el id y el motivo
        except OSError as e: # si no se pudo abrir el archivo
            if e.errno == errno.ENOENT: # el archivo no existe
                print(f"No se encontro el archivo: {ruta}")
            elif e.errno == errno.EACCES: # no hay permiso para abrirlo
                print(f"No hay permiso para abrir el archivo: {ruta}")
            else: # cualquier otro error del sistema
                print(f"Error al abrir el archivo: {e}")
            return 0, [] # no se cargo nada

        # resumen de la carga
        print(f"Conciertos cargados: {cargados}")
        print(f"Conciertos rechazados: {len(rechazados)}")
        for id_concierto, motivo in rechazados: # desempaca cada tupla (id, motivo)
            print(f"  - {id_concierto}: {motivo}")
        return cargados, rechazados