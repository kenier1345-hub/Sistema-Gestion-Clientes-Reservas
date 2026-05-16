from excepciones import ClienteError

class Cliente:
    def __init__(self, nombre, correo):
        if not nombre or not correo:
            raise ClienteError("Datos de cliente inválidos")
        self.__nombre = nombre
        self.__correo = correo

    def validar(self):
        if "@" not in self.__correo:
            raise ClienteError("Correo inválido")

    def __str__(self):
        return f"Cliente: {self.__nombre}, Correo: {self.__correo}"

