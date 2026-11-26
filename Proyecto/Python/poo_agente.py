class AgenteInmobiliario:
    nombre: str
    def __init__(self, nombre: str):
        self.nombre = nombre

    def presentarse(self):
        print("Mi nombre es: ", self.nombre)
