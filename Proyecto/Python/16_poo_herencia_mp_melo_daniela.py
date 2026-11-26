class AgenteInmobiliario:
    nombre: str

    def __init__(self, nombre: str):
        self.nombre = nombre

    def presentarse(self):
        print("Mi nombre es:", self.nombre)


class AgenteSenior(AgenteInmobiliario):
    def __init__(self, nombre):
        super().__init__(nombre)

    def gestionar_inmueble(self):
        print(self.nombre, "está gestionando una propiedad de alto valor")


asesora = AgenteSenior("María Fernanda López")
asesora.presentarse()
asesora.gestionar_inmueble()


class Inmueble:
    nombre: str
    precio: int

    def __init__(self, nombre: str, precio: int):
        self.nombre = nombre
        self.precio = precio

    def mostrar_informacion(self):
        print("Inmueble:", self.nombre)
        print("Precio:", self.precio)


class InmuebleValorizable(Inmueble):
    def __init__(self, nombre: str, precio: int):
        super().__init__(nombre, precio)

    def actualizar_precio(self, incremento: int):
        if incremento > 0:
            self.precio += incremento


casa = InmuebleValorizable("Casa en Quito", 120000)
print("======= ANTES DE ACTUALIZAR PRECIO =======")
casa.mostrar_informacion()
casa.actualizar_precio(5000)
print("======= DESPUÉS DE ACTUALIZAR PRECIO =======")
casa.mostrar_informacion()
