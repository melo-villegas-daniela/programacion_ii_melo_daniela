#Operadores
"""
Operadores aritmeticos:
- + (suma)
- - (resta)
- * (multiplicacion)
- / (division)
- % (modulo)
- ** (potencia)
"""
valor1 = 10
valor2 = 3
suma = valor1 + valor2
resta = valor1 - valor2
multiplicacion = valor1 * valor2
division = valor1 / valor2
modulo = valor1 % valor2
potencia = valor1 ** valor2

print("Suma:", suma)
print("Resta:", resta)
print("Multiplicacion:", multiplicacion)
print("Division:", division)
print("Modulo:", modulo)
print("Potencia:", potencia)

print("Tabla de multiplicar del 5")
multiplicador = 5
print("multiplicador x 1 =", multiplicador  * 1)
print("multiplicador x 2 =", multiplicador  * 2)
print("multiplicador x 3 =", multiplicador  * 3)
print("multiplicador x 4 =", multiplicador  * 4)
print("multiplicador x 5 =", multiplicador  * 5)
print("multiplicador x 6 =", multiplicador  * 6)
print("multiplicador x 7 =", multiplicador  * 7)
print("multiplicador x 8 =", multiplicador  * 8)
print("multiplicador x 9 =", multiplicador  * 9)
print("multiplicador x 10 =", multiplicador  * 10)

print("Area de un triangulo con base 5 y la altura 10:", (5 * 10) / 2)

#Operadores de comparacion
"""
- == (igual)
- != (distinto)
- > (mayor que)
- < (menor que)
- <= (mayor o igual que)
- >= (menor o igual que)
"""

precio_casa = 950
presupuesto_maximo = 100

print("¿El precio de la casa es mayor que el presupuesto máximo?", precio_casa > presupuesto_maximo)
print("¿El precio de la casa es menor que el presupuesto máximo?", precio_casa < presupuesto_maximo)
print("¿El precio de la casa es igual al presupuesto máximo?", precio_casa == presupuesto_maximo)

#Operadores logicos
"""
- and (y)
- or (o)
- not (no)
"""

servicios_basicos_funcionando = True
documentacion_funcionando = False
presupuesto_cliente = 80

print("¿Todos los servicios del inmueble estan funcionando?", servicios_basicos_funcionando and documentacion_funcionando)
print("Algunos servicios del inmueble estan funcionando?", servicios_basicos_funcionando or documentacion_funcionando)
print("¿Los servicios básicos no estan funcionando?", not servicios_basicos_funcionando)

cantidad_servicios_basicos = 2
cantidad_habitaciones = 4
presupuesto_cliente = 80

print( "¿El inmueble tiene 2 servicios básicos y 4 habitaciones?")
print(cantidad_servicios_basicos >= 2 and cantidad_habitaciones >= 4 and presupuesto_cliente >= 50)
print("¿El inmueble tiene 2 servicios básicos o 4 habitaciones?")
print(cantidad_servicios_basicos >= 2 or cantidad_habitaciones >= 4 or presupuesto_cliente >= 50)
print("¿El inmueble no tiene al menos 2 servicios básicos?")
print(not cantidad_servicios_basicos >= 2 and presupuesto_cliente > 50 and cantidad_habitaciones >= 4)

#Operadores de asignacion
"""
- = (asignacion)
- += (suma y asignacion)
- -= (resta y asignacion)
- *= (multiplicacion y asignacion)
- /= (division y asignacion)
- %= (modulo y asignacion)
- **= (potencia y asignacion)
"""

precio = 100
print("Precio inicial:", precio)
precio += 50
print("Precio despues de incrementar 50:", precio)
precio -= 30
print("Precio despues de reducir 30:", precio)
multiplicador = 2
precio *= multiplicador
print("Precio despues de multiplicar:", precio)
divisior = 4
precio /= divisior
print("Precio despues de dividir:", precio)
modulo = 7
precio %= modulo
print("Precio despues de aplicar modulo:", precio)
precio **= 2
print("Precio despues de aplicar potencia:", precio)

#Precencia de operadores
"""
1. ()
2. ** (potencia)
3. * / % (multiplicacion, division, modulo)
4. + - (suma, resta)
"""

resultado_1 = 10 + 5 * 2
print("Resultado 1:", resultado_1)
resultado_2 = (10 + 5) * 2
print("Resultado 2:", resultado_2)
resultado_3 = 10 + 5 * 2 ** 2
print("Resultado 3:", resultado_3)