"""
Módulo: usuario.py
Parte C - Usuarios - Sebastian Cortes
Descripción: clase padre d usuarios
"""

class Usuario:

    def __init__(self, nombre):
        self.__nombre = nombre

    @property
    def nombre(self):
        return self.__nombre

    def __str__(self):
        return f"Usuario: {self.__nombre}"

    def __repr__(self):
        return f"Usuario('{self.__nombre}')"
