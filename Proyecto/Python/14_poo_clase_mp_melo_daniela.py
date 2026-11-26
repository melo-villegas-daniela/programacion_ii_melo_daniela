class AgenteInmobiliario:
    nombre: str
    propiedades_vendidas: int

    def __init__(self, nombre: str, propiedades_vendidas: int):
        self.nombre = nombre
        self.propiedades_vendidas = propiedades_vendidas

    def saludar(self):
        print("Hola, soy:", self.nombre)

    def registrar_venta(self):
        self.propiedades_vendidas += 1

    def mostrar_resultados(self):
        print("Asesor:", self.nombre)
        print("Propiedades vendidas:", self.propiedades_vendidas)


asesor = AgenteInmobiliario("Carlos Andrade", 9)
asesor.saludar()
print("Nombre del asesor:", asesor.nombre)
print("Propiedades vendidas:", asesor.propiedades_vendidas)
asesor.registrar_venta()
asesor.mostrar_resultados()


class RadarInmobiliario:
    zona1: int
    zona2: int

    def __init__(self, zona1: int, zona2: int):
        self.zona1 = zona1
        self.zona2 = zona2

    def contar_propiedades(self):
        propiedades_encontradas = self.zona1 + self.zona2
        print("Propiedades encontradas:", propiedades_encontradas)


radar_inmobiliario = RadarInmobiliario(3, 2)
radar_inmobiliario.contar_propiedades()
