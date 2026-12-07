"""
Módulo: cliente.py
Parte C - Usuarios - Sebastian Cortes
Descripción: clase que representa a un cliente regular
"""

from .usuario import Usuario


class Cliente(Usuario):

    def __init__(self, nombre):
        super().__init__(nombre)

    def __str__(self):
        return f"Cliente: {self.nombre}"

    def __repr__(self):
        return f"Cliente('{self.nombre}')"
