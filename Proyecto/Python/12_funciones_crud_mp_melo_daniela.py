portafolio = [
    {"INM-001" : {
        "nombre": "Casa familiar",
        "presupuesto": 80
        }
    },
    {
        "INM-002": {
            "nombre": "Departamento en Quito",
            "presupuesto": 35
        }
    }
]

def create_inmueble(inmueble):
    portafolio.append(inmueble)

def update_inmueble(inmueble_updated, index):
    portafolio[index].update(inmueble_updated)

def read_inmueble(index):
    return portafolio[index]

def delete_inmueble(index):
    return portafolio.pop(index)

print(portafolio)

new_inmueble = {"INM-003": {
        "nombre": "Departamento en Quito 2",
        "presupuesto": 80
        }
}
create_inmueble(new_inmueble)
print(portafolio)
inmueble_updated = {"INM-006": {
        "nombre": "Departamento en Quito 3",
        "presupuesto": 85
        }
}
update_inmueble(inmueble_updated,2)
print(portafolio)
print(read_inmueble(2))
print(delete_inmueble(2))
print(portafolio)