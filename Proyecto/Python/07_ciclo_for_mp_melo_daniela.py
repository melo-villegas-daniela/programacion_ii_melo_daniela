# ciclo for
inmuebles=[
    "Casa familiar",
    "Departamento en Quito", 
    "Local comercial"
]
for inmueble in inmuebles:
    print("Inspeccionando", inmueble)

print("Inspeccion realizada")

rondas = range(1,6)

print("Tipo de Rondas:" , type(rondas))
for ronda in rondas:
    print(f"Ronda de visitas {ronda}")
    print (f"Tipo de dato ronda: {type(ronda)}")

inmuebles = range(1,17,3)

print("Tipo de inmuebles:", type(inmuebles))
for inmueble in inmuebles:
    print(f"Revisar : inmueble INM-{inmueble}")
    print(f"Tipo de dato inmueble: {type(inmueble)}")

ciudades_ec=[
    "Quito", 
    "Cumbayá", 
    "Guayaquil",]

recorrido = enumerate (ciudades_ec, start=5)

for posicion, ciudad in recorrido:
    print(f"Destino {posicion}: {ciudad}")
    print(f"Tipos de dato {type(posicion)}: {type(ciudad)}")

ciudades = [
    "Ecuador",
    "Venezuela",
    "Chile",
    "Colombia",
    "Brazil",
    "Estados Unidos"
]

for ciudad in ciudades:
    if ciudad == "Chile":
        continue
    if ciudad == "Brazil":
        break
    print(f"Ciudad visitada: {ciudad}")

agente = {}
agente_activo = {
    "nombre": "María Fernanda López",
    "ventas_mes": "120",
    "especialidad": "venta de casas",
    "visitas": ["visita casa Cumbayá", "tasación departamento La Carolina","entrega de llaves local comercial"],
    "descripcion": {
        "experiencia_anios": 5,
        "zona": "Quito norte"
    }
}
print(agente_activo)
inmueble = dict(nombre="INM-001", habitaciones= 8, banos=2 )
print(inmueble)

agente["nombre"] = "Luck"
agente["ventas_mes"] = 150
print(agente)

for clave, valor in agente_activo.items():
    print(f"{clave} - {valor}")