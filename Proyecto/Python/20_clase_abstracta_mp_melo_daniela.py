from abc import ABC, abstractmethod

class InmuebleAbstracto(ABC):
    modelo: str
    def __init__(self,modelo:str):
        self.modelo = modelo

    @abstractmethod
    def publicar(self):
        pass

class InmuebleCasa(InmuebleAbstracto):

    def __init__(self, modelo: str):
        super().__init__(modelo)

    def publicar(self):
        print( self.modelo, " se publica con servicios básicos incluidos")

class InmuebleDepartamento(InmuebleAbstracto):

    def __init__(self, modelo: str):
        super().__init__(modelo)

    def publicar(self):
        print( self.modelo, " se publica inmediatamente")

inmueble_casa = InmuebleCasa("Casa familiar")
inmueble_departamento = InmuebleDepartamento("Departamento en Quito")
inmueble_casa.publicar()
inmueble_departamento.publicar()

