import logging
from excepciones import ReservaError

logging.basicConfig(filename="logs/sistema_logs.txt",
                    level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

class Reserva:
    def __init__(self, cliente, servicio, duracion):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):
        try:
            costo = self.servicio.calcular_costo(horas=self.duracion)
            self.estado = "Confirmada"
            logging.info(f"Reserva confirmada: {self.cliente} - {self.servicio.nombre} - Costo: {costo}")
        except Exception as e:
            logging.error(f"Error al confirmar reserva: {e}")
            raise ReservaError("No se pudo confirmar la reserva") from e

    def cancelar(self):
        self.estado = "Cancelada"
        logging.info(f"Reserva cancelada: {self.cliente} - {self.servicio.nombre}")
