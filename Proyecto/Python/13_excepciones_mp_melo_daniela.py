print("==== VALIDACIÓN DE PRECIOS ====")
precio_texto = "ochenta"
try:
    precio = int("mucho")
    print(precio)
except ValueError:
    print("Error: debe ser numerico")

print("Fin del sistema")

"""
No Especifica en except captura todos errores
ValueError
TypeError
KeyError --> Diccionario
IndexError --> Indice arreglo no exite
ZeroDivisionError --> algo entre cero
"""


def calcular_precio(total, cantidad):
    try:
        resultado = total/cantidad
        return resultado
    except ZeroDivisionError as error:
        print("Error: division entre cero", error)
    except TypeError:
        print("Error: valores deben ser numericos")

print("Caso 1:", calcular_precio(100,4))
print("Caso 2:", calcular_precio(100,0))
print("Caso 1:", calcular_precio(100,"cuatro"))

print("========TASACION INM-001========")
try:
    precio = int("cuatro")
    print("precio", precio)
except ValueError:
    print ("Error de lectura del avalúo")
else:
    print("tasacion completada")
finally:
    print("Cerrando tasacion")

def validar_precio(precio):
    if type(precio) is not int:
        raise TypeError("El precio debe ser un número entero")
    if precio <0 or precio>1000000:
        raise ValueError("El precio debe estar entre 0 y 1000000")
    return precio
try:
    resultado = validar_precio(60)
    print("Precio", resultado)
except (TypeError,ValueError) as error:
    print("Error", error)