# Sistema Integral de Gestión de Clientes, Servicios y Reservas – Software FJ

## 🎯 Objetivo
Desarrollar un sistema integral orientado a objetos, sin uso de bases de datos, capaz de gestionar clientes, servicios y reservas para la empresa ficticia **Software FJ**.  
El sistema aplica rigurosamente los principios de la programación orientada a objetos (abstracción, herencia, polimorfismo, encapsulación) y el manejo avanzado de excepciones, garantizando estabilidad y robustez.

## 🛠️ Estructura del proyecto
- **Entidad (abstracta):** clase base para validaciones generales.
- **Cliente:** clase con encapsulación de datos personales y validaciones robustas.
- **Servicio (abstracta):** clase base para servicios especializados.
  - `ReservaSala`
  - `AlquilerEquipo`
  - `AsesoriaEspecializada`
- **Reserva:** integra cliente, servicio, duración y estado.  
  Métodos: confirmar, cancelar y procesar reservas con manejo de excepciones.
- **Excepciones personalizadas:** control de errores como servicios no disponibles o parámetros inválidos.
- **Logs:** registro de eventos y errores en el archivo `logs.txt`.

## ▶️ Ejecución
1. Clona el repositorio:
   ```bash
   git clone https://github.com/usuario/repositorio-proyecto.git
