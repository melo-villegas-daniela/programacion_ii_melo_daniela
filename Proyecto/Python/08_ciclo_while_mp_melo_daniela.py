presupuesto = 100
visita = 1

while presupuesto >=20:
    print(f"visita {visita}")
    print(f"Presupuesto inicial: {presupuesto}")

    presupuesto -=20
    print(f"Presupuesto restante: {presupuesto}")
    visita +=1

print("visitas finalizadas")