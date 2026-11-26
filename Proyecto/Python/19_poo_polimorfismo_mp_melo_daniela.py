class AgenteInmobiliario:
    nombre: str
    ventas_iniciales: int
    meses_experiencia: int

    def __init__(self, nombre: str, ventas_iniciales: int, meses_experiencia: int):
        self.nombre = nombre
        self.ventas_iniciales = ventas_iniciales
        self.meses_experiencia = meses_experiencia

    def atender_cliente(self):
        print(f"{self.nombre} atiende una consulta inmobiliaria")

    def calcular_comision(self):
        return self.ventas_iniciales

class AsesorVentas(AgenteInmobiliario):
    def __init__(self, nombre: str, ventas_iniciales: int, meses_experiencia: int):
        super().__init__(nombre, ventas_iniciales, meses_experiencia)

    def atender_cliente(self):
        print (self.nombre, "gestiona una venta")

    def calcular_comision(self):
        return self.ventas_iniciales + self.meses_experiencia*100
    
class AsesorAlquileres(AgenteInmobiliario):
    def __init__(self, nombre: str, ventas_iniciales: int, meses_experiencia: int):
            super().__init__(nombre, ventas_iniciales, meses_experiencia)

    def atender_cliente(self):
        print (self.nombre, "gestiona un alquiler")

    def calcular_comision(self):
        return self.ventas_iniciales + self.meses_experiencia*150

asesor_venta = AsesorVentas("Carlos", 150, 5)
asesora_alquiler = AsesorAlquileres("María", 200, 8)
asesor_venta.atender_cliente()
asesora_alquiler.atender_cliente()
print(asesor_venta.calcular_comision())
print(asesora_alquiler.calcular_comision())