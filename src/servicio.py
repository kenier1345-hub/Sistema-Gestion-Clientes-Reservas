from abc import ABC, abstractmethod
from excepciones import ServicioError

class Servicio(ABC):
    def __init__(self, nombre, costo_base):
        self.nombre = nombre
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self, **kwargs):
        pass

    def validar(self):
        if self.costo_base <= 0:
            raise ServicioError("Costo base inválido")

class Sala(Servicio):
    def calcular_costo(self, horas=1):
        return self.costo_base * horas

class Equipo(Servicio):
    def calcular_costo(self, dias=1):
        return self.costo_base * dias

class Asesoria(Servicio):
    def calcular_costo(self, horas=1, descuento=0):
        return (self.costo_base * horas) - descuento

