"""
Módulo: administrador.py
Parte C - Usuarios - Sebastian cortes
Descripción: clase del administrador
"""

from .usuario import Usuario

class Administrador(Usuario):

    def __init__(self, nombre):
        super().__init__(nombre)

    def __str__(self):
        return f"Administrador: {self.nombre}"

    def __repr__(self):
        return f"Administrador('{self.nombre}')"
