class AgenteInmobiliario:
    nombre: str
    __comision: int

    def __init__(self, nombre: str, comision: int):
        self.nombre = nombre
        self.__comision = comision

    def get_comision(self):
        return self.__comision

maria = AgenteInmobiliario("maria", 8000)
print("AgenteInmobiliario: ", maria.nombre)
print("Comisión acumulada: ", maria.get_comision())

class CuentaGarantia:
    titular: str
    __saldo: int

    def __init__(self, titular: str, saldo: int):
        self.titular = titular
        self.__saldo = saldo

    def get_saldo(self):
        return self.__saldo

    def retirar_dinero(self, cantidad: int):
        if cantidad >0 and cantidad<=self.__saldo:
            self.__saldo -= cantidad
            print("Retiro realizado", cantidad)
        else:
            print("Retiro no permitido")

cuenta = CuentaGarantia("Jorge Pérez", 5000)
print("Titular: ", cuenta.titular)
print("Saldo inicial:", cuenta.get_saldo())
cuenta.retirar_dinero(500)
print("Saldo final", cuenta.get_saldo())

class AlmacenLlaves:
    __cantidad: int
    def __init__(self, __cantidad= int):
        self.__cantidad = __cantidad

    def get_cantidad(self):
        return self.__cantidad
    
    def set_cantidad(self, cantidad_nueva):
        if cantidad_nueva >= 0:
            self.__cantidad = cantidad_nueva
        else:
            raise ValueError ("La nueva cantidad no puede ser un numero negativo")
    
    def entregar_llaves(self, cantidad):
        if cantidad <= 0:
            print("La cantidad ingresada no pude ser negativa ")
        elif cantidad <= self.__cantidad:
            self.__cantidad -= cantidad
            print(f"Se entrega {cantidad} llaves")
        else:
            print(f"No hay suficientes llaves disponibles")

almacen = AlmacenLlaves(10)
almacen.entregar_llaves(3)
almacen.entregar_llaves(9)

print(f"Cantidad final disponible de llaves: {almacen.get_cantidad()}")