# Ejercicio ORM — Inmobiliaria Horizonte

Abrir la consola de Django:

```bash
python manage.py shell
```

## Consultar inmuebles

```python
from tasks.models import Inmueble, Asesor, Cliente, ProyectoInmobiliario

Inmueble.objects.all()

Inmueble.objects.create(
    nombre="Casa familiar en Quito",
    tipo_inmueble="Casa",
    ubicacion="La Carolina, Quito",
    precio=145000,
    operacion="VENTA",
    disponible=True,
)

Inmueble.objects.create(
    nombre="Departamento amoblado",
    tipo_inmueble="Departamento",
    ubicacion="Cumbayá, Quito",
    precio=850,
    operacion="ALQUILER",
    disponible=True,
)

Inmueble.objects.filter(operacion="VENTA")
Inmueble.objects.filter(precio__gte=100000)
Inmueble.objects.filter(ubicacion__icontains="Quito")
Inmueble.objects.get(pk=1)
```

## Registrar asesores y clientes

```python
asesor = Asesor.objects.create(
    nombre="María Fernanda López",
    telefono="0991234567",
    correo="maria@inmohorizonte.ec",
)

cliente = Cliente.objects.create(
    asesor=asesor,
    nombre="Carlos Andrade",
    telefono="0987654321",
    correo="carlos@email.com",
)

asesor.clientes.all()
cliente.asesor
```

## Proyectos y seguimientos

```python
proyecto = ProyectoInmobiliario.objects.create(
    nombre="Comercialización de propiedades en Quito",
    descripcion="Captación y promoción de casas y departamentos.",
)

proyecto.seguimientos.all()
```

Los ejemplos muestran operaciones ORM de creación, consulta, filtros y relaciones entre modelos.
