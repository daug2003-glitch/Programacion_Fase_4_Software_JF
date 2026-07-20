# =============================================================================
# Name: DAVID ALEJANDRO URIBE GUERRERO 
# Code: 1084450082
# Course: 213023_2
# Problem: Software JF
# =============================================================================

import abc
import datetime

# =============================================================================
# 1. Clase Abatracta Genaral del Sistema 
# =============================================================================
class EntidadSistema(abc.ABC):
    """Clase abstracta que representa entidades generales del sistema."""

    @abc.abstractmethod
    def obtener_detalles(self) -> str:
        pass

# =============================================================================
# 2. Clase Cliente
# =============================================================================
class Cliente(EntidadSistema):
"""Clase Cliente con validaciones robustas y encapsulación."""
    
    def __init__(self, id_cliente: str, nombre: str, correo: str):
        # Atributos privados (Encapsulación)
        self.__id_cliente = id_cliente
        self.__nombre = nombre
        self.__correo = correo
        self.validar_datos()

    def validar_datos(self):
        """Validaciones estrictas de los datos personales."""
        if not self.__id_cliente or not isinstance(self.__id_cliente, str):
            raise ValueError("El ID del cliente debe ser un texto válido.")
        if not self.__nombre or len(self.__nombre.strip()) < 3:
            raise ValueError("El nombre debe tener al menos 3 caracteres.")
        if "@" not in self.__correo or "." not in self.__correo:
            raise ValueError("El formato del correo electrónico es inválido.")
