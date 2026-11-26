from poo_agente import AgenteInmobiliario


class AgenteSenior(AgenteInmobiliario):
    def __init__(self, nombre):
        super().__init__(nombre)

    def captar_cliente(self):
        print(self.nombre, "está asesorando a un cliente")


asesor = AgenteSenior("Carlos Andrade")
asesor.presentarse()
asesor.captar_cliente()
