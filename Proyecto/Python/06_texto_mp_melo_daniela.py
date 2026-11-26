# string cadenas de caracteres
agente = "Carlos Andrade"
agente_junior = "María Fernanda López"
inmueble = "INM-001"
ciudad = "Quito"
codigo = "327"

print("El agente inmobiliario es: " + agente)
print("El agente inmobiliario", type(agente))
print("El agente junior es:" + agente_junior)
print("El agente junior", type(agente_junior))    
print("El inmueble es:" + inmueble)
print("El inmueble", type(inmueble))
print("La ciudad es:" + ciudad)
print("La ciudad", type(ciudad))  
print("El codigo es:" + codigo) 
print("El codigo", type(codigo))

longitud_agente = len(agente)
print("La longitud del nombre del agente inmobiliario es:" + str(longitud_agente))
longitud_agente_junior = len(agente_junior)
print("La longitud del nombre del agente junior es:" + str(longitud_agente_junior))

mensaje = "La Inmobiliaria Horizonte ha abierto una nueva oficina en Quito"
print ("El mensaje es:" + mensaje)
mensaje_mayusculas = mensaje.upper()
print ("El mensaje en mayusculas es:" + mensaje_mayusculas)
mensaje_minusculas = mensaje.lower()
print ("El mensaje en minusculas es:" + mensaje_minusculas)

comunicado = "Los agentes inmobiliarios son enviados a Quito."
print("El comunicado es:" + comunicado)
nuevo_comunicado = comunicado.replace("Quito", "Cumbayá")
print("El nuevo comunicado es:" + nuevo_comunicado)

ciudades = "Quito, Cumbayá, Guayaquil, Cuenca"
ciudades_lista = ciudades.split(", ")
print("La lista de ciudades es:" + str(ciudades_lista))
print( "La primera ciudad es:" + ciudades_lista[0])

inmueble = "INM-001"
print("El inmueble es:" + inmueble)
print("El primer caracter del inmueble es:" + inmueble[0])
print("El segundo caracter del inmueble es:" + inmueble[1])
print("El tercer caracter del inmueble es:" + inmueble[2])
print("El cuarto caracter del inmueble es:" + inmueble[3])
print("El quinto caracter del inmueble es:" + inmueble[4])
print("El ultimo caracter del inmueble es:" + inmueble[-1])

ciudad = "    Quito   "
print("La ciudad es:" + ciudad)
print("La ciudad sin espacios es:" + ciudad.strip()) 