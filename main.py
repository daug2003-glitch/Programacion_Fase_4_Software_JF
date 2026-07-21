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

# Getters para acceder a la información protegida
    @property
    def id_cliente(self):
        return self.__id_cliente

    @property
    def nombre(self):
        return self.__nombre

    def obtener_detalles(self) -> str:
        return f"Cliente ID: {self.__id_cliente} | Nombre: {self.__nombre} | Correo: {self.__correo}"


# ============================================================================
# 3. Clase Abstracta de Servicios y Derivadas
# ============================================================================
class Servicio(EntidadSistema, abc.ABC):
    """Clase abstracta Servicio para herencia y polimorfismo."""
    
    def __init__(self, id_servicio: str, nombre_servicio: str, costo_base: float):
        self.id_servicio = id_servicio
        self.nombre_servicio = nombre_servicio
        self.costo_base = costo_base

    @abc.abstractmethod
    def calcular_costo(self, **kwargs) -> float:
        """Método abstracto para calcular costos con polimorfismo."""
        pass


class ReservaSala(Servicio):
    """Servicio especializado 1: Reserva de salas."""
    
    def calcular_costo(self, horas: int = 1, descuento: float = 0.0) -> float:
        # Método sobrecargado/variante mediante parámetros opcionales
        if horas <= 0:
            raise ValueError("Las horas de reserva deben ser mayores a cero.")
        total = (self.costo_base * horas) - descuento
        return max(0.0, total)

def obtener_detalles(self) -> str:
        return f"Servicio [Salas]: {self.nombre_servicio} (Costo por hora: ${self.costo_base})"


class AlquilerEquipo(Servicio):
    """Servicio especializado 2: Alquiler de equipos."""
    
    def calcular_costo(self, dias: int = 1, impuesto: float = 0.19) -> float:
        if dias <= 0:
            raise ValueError("Los días de alquiler deben ser mayores a cero.")
        total = (self.costo_base * dias) * (1 + impuesto)
        return total

    def obtener_detalles(self) -> str:
        return f"Servicio [Equipos]: {self.nombre_servicio} (Costo por día: ${self.costo_base})"


class AsesoriaEspecializada(Servicio):
    """Servicio especializado 3: Asesorías especializadas."""
    
    def calcular_costo(self, es_festivo: bool = False) -> float:
        # Incremento si se realiza en día festivo
        recargo = 1.25 if es_festivo else 1.0
        return self.costo_base * recargo

    def obtener_detalles(self) -> str:
        return f"Servicio [Asesoría]: {self.nombre_servicio} (Costo base: ${self.costo_base})"


# ========================================================================
# 4. Clase Reserva
# ========================================================================
class Reserva:
    """Clase Reserva que integra Cliente y Servicio."""
    
    def __init__(self, id_reserva: str, cliente: Cliente, servicio: Servicio, duracion: int):
        if not isinstance(cliente, Cliente):
            raise TypeError("Se requiere un objeto de tipo Cliente válido.")
        if not isinstance(servicio, Servicio):
            raise TypeError("Se requiere un objeto de tipo Servicio válido.")
            
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion  # Puede representar horas o días según el servicio
        self.estado = "Pendiente"

    def procesar_reserva(self):
        """Simula la confirmación de la reserva aplicando el cálculo del servicio."""
        if self.duracion <= 0:
            raise ValueError("La duración de la reserva debe ser una cantidad positiva.")
        self.estado = "Confirmada"
        return f"Reserva {self.id_reserva} exitosa para {self.cliente.nombre}."


# ==========================================================================
# 5. Simulación y Registros de Eventos (Logs)
# ==========================================================================
def registrar_log(mensaje: str):
    """Registra los eventos y errores en un archivo externo de texto (log)."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("registro_eventos.log", "a", encoding="utf-8") as archivo:
        archivo.write(f"[{timestamp}] {mensaje}\n")


if __name__ == "__main__":
    print("--- Sistema Integral de Gestión de Software FJ ---")
    registrar_log("Inicio del sistema correctamente.")
