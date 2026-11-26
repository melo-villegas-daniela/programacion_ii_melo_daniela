"""
Control del portafolio inmobiliario
"""
inmuebles = [
    {
        "nombre": "Casa familiar",
        "presupuesto": 80,
        "inmuebles": ["INM-001", "INM-002"]
    },
    {
        "nombre": "Casa en Cumbayá",
        "presupuesto": 35,
        "inmuebles": ["INM-003"]
    },
    {
        "nombre": "Local comercial",
        "presupuesto": 65,
        "inmuebles": ["INM-001", "INM-002"]
    }
]

inmuebles_listos = 0
inmuebles_ajustados = 0
total_inmuebles = 0
total_ciclos = 0
for numero, inmueble in enumerate(inmuebles, start=1):
    print (f"---Inmueble :{numero}-{inmueble}")
    if inmueble["presupuesto"]>=50:
        print("Estado inicial: LISTO")
        inmuebles_listos+=1
    else:
        print("Estado inicial: AJUSTAR PRESUPUESTO")
        inmuebles_ajustados+=1
        ciclo=0
        while inmueble["presupuesto"] <= 50:
            ciclo+=1
            inmueble["presupuesto"]+=10
        total_ciclos +=ciclo
        print("Ajuste de presupuesto completado")
        print("Estado final: LISTO")
    total_inmuebles+=len(inmueble["inmuebles"])
    for inmueble in inmueble["inmuebles"]:
        print(f"inmueble : {inmueble}")

print("===============================")
print("RESUMEN")
print("===============================")
print(f"Total inmuebles:{len(inmuebles)} ")
print(f"Inmuebles listos inicialmente:{inmuebles_listos} ")
print(f"Inmuebles con presupuesto ajustado:{inmuebles_ajustados} ")
print(f"Total códigos de inmueble:{total_inmuebles} ")
print(f"Total ciclos:{total_ciclos} ")