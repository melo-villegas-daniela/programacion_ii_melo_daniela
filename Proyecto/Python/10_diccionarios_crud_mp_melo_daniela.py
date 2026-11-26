inmuebles = [
    {
        "codigo": "INM-001",
        "tipo": "Departamento",
        "precio": 90,
        "activo" : True  
    },
    {
        "codigo": "INM-002",
        "tipo": "Departamento",
        "precio": 40,
        "activo" : False  
    },
    {
        "codigo": "INM-003",
        "tipo": "Casa",
        "precio": 80,
        "activo" : True  
    }         
]
cantidad_inmuebles = len(inmuebles)
print(cantidad_inmuebles)
print(inmuebles)
nuevo_inmueble={
        "codigo": "INM-004",
        "tipo": "Departamento",
        "precio": 100,
        "activo" : True  
    }   
#CRUD
#CREATE
inmuebles.append(nuevo_inmueble)
print(len(inmuebles))
print(inmuebles)
#READ
inmueble = inmuebles[0]
print(f"Codigo: {inmueble["codigo"]}")
print(f"Tipo: {inmueble["tipo"]}")
print(f"Precio: {inmueble["precio"]}")
print(f"Activo: {inmueble["activo"]}")
#UPDATE
inmueble = inmuebles[2]
inmueble["codigo"]= "INM-005"
inmueble["precio"]= 85
inmueble["activo"]= False
print(f"inmuebles : {inmuebles}")
#DELETE
eliminado =inmuebles.pop(2)
print(f"inmuebles : {inmuebles}")