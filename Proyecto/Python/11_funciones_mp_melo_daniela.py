## FUNCIONES
# Funciones sin parametros o simples
def activar_sistema():
    print("== sistema de gestión inmobiliaria")
    print("Sistema de control activado")

activar_sistema()

#Funciones con parametros

def saludar_agente(nombre):
   print(f"Bienvenido a nuestro equipo inmobiliario: {nombre}")

saludar_agente("Carlos Andrade")
saludar_agente("María Fernanda López")

def mostrar_inmueble(nombre, presupuesto):
   print(f"inmueble: {nombre}")
   print(f"cantidad presupuesto: {presupuesto}")

mostrar_inmueble("Casa familiar", 80)

#Funciones que devuelven datos o informacion
#Return
def calcular_presupuesto(inicial, consumo):
   restante = inicial - consumo
   return restante

resultado = calcular_presupuesto(100, 25)
print(f"Presupuesto:{resultado}")

def calcular_presupuesto2(inicial, consumo):
   return inicial-consumo

print(f"Presupuesto:{calcular_presupuesto2(100,15)}")

def inmueble_preparado(presupuesto):
   return presupuesto>=50

if inmueble_preparado(800):
   print("Inmueble listo para publicarse")
else:
   print("Revise el presupuesto de comercialización")

