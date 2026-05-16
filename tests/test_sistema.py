import unittest
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from cliente import Cliente, ClienteError
from servicio import Sala, ServicioError
from reserva import Reserva, ReservaError

class TestSistema(unittest.TestCase):
    def test_cliente_valido(self):
        cliente = Cliente("Ana", "ana@example.com")
        self.assertIsNotNone(cliente)

    def test_cliente_invalido(self):
        with self.assertRaises(ClienteError):
            Cliente("", "correo_invalido")

    def test_sala_costo(self):
        sala = Sala("Sala de juntas", 100)
        self.assertEqual(sala.calcular_costo(horas=2), 200)

    def test_reserva_confirmada(self):
        cliente = Cliente("Pedro", "pedro@example.com")
        sala = Sala("Sala de juntas", 100)
        reserva = Reserva(cliente, sala, 2)
        reserva.confirmar()
        self.assertEqual(reserva.estado, "Confirmada")

if __name__ == "__main__":
    unittest.main()

