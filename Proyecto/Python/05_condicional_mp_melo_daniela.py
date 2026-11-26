# Condicional if
# Simple

presupuesto = 5
if presupuesto >= 10:
    print("Puedes publicar el inmueble")

# Condicional if-else
presupuesto_disponible = int(input("Ingresa tu presupuesto disponible en dólares: "))
precio_inmueble = int(input("Ingresa el precio del inmueble: "))
if presupuesto_disponible >= precio_inmueble:
    print("Puedes comprar el inmueble")
else:
    print("No tienes suficiente presupuesto para comprar el inmueble")

# if anidado
if presupuesto_disponible >= precio_inmueble:
    print("Puedes comprar el inmueble")
    if presupuesto_disponible > precio_inmueble:
        print("Te sobra presupuesto")
    else:
        print("Tu presupuesto cubre justo el precio")
else:
    print("No tienes suficiente presupuesto para comprar el inmueble")

# Condicional if-elif-else
if presupuesto_disponible > precio_inmueble:
    print("Puedes comprar el inmueble y te sobra presupuesto")
elif presupuesto_disponible == precio_inmueble:
    print("Puedes comprar el inmueble y tu presupuesto cubre justo el precio")
else:
    print("No tienes suficiente presupuesto para comprar el inmueble")

# Condicional if-elif-else
tipo_inmueble = input("Ingresa el tipo de inmueble (casa, departamento, local): ")
if tipo_inmueble == "casa" and presupuesto_disponible >= precio_inmueble and tipo_inmueble == "departamento":
    print("Puedes comprar el inmueble y te sobra presupuesto")
elif tipo_inmueble == "departamento" and presupuesto_disponible >= precio_inmueble:
    print("Puedes comprar el inmueble y te sobra presupuesto")
elif tipo_inmueble == "local" and presupuesto_disponible >= precio_inmueble:
    print("Puedes comprar el inmueble y te sobra presupuesto")
else:
    print("No tienes suficiente presupuesto para comprar el inmueble")

precio = 0
total = 0

area_inmueble = float(input("Ingrese el área del inmueble en m2 (puede tener decimales):"))

print("Zonas de Quito:")
print("1. Norte")
print("2. Centro")
print("3. Sur")
zona_inmueble = int(input("Dependiendo de la zona del inmueble, ingrese el numero correspondiente:" ))
if zona_inmueble == 1:
    precio = 5
    total = precio * area_inmueble
elif zona_inmueble == 2:
    precio = 7.5
    total = precio * area_inmueble
elif zona_inmueble == 3:
    precio = 10
    total = precio * area_inmueble
else: 
    print(" La zona que escogiste no esta disponible")

print ("El precio total del inmueble es de: ", total)