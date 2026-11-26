from django.db import models


class ProyectoInmobiliario(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Seguimiento(models.Model):
    class Estado(models.TextChoices):
        PENDIENTE = "PENDIENTE", "Pendiente"
        EN_PROCESO = "EN_PROCESO", "En proceso"
        COMPLETADO = "COMPLETADO", "Completado"

    proyecto = models.ForeignKey(
        ProyectoInmobiliario,
        on_delete=models.CASCADE,
        related_name="seguimientos",
    )
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.PENDIENTE,
    )
    fecha_limite = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo


class Inmueble(models.Model):
    class TipoOperacion(models.TextChoices):
        VENTA = "VENTA", "Venta"
        ALQUILER = "ALQUILER", "Alquiler"

    nombre = models.CharField(max_length=120)
    tipo_inmueble = models.CharField(max_length=60)
    ubicacion = models.CharField(max_length=150)
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    operacion = models.CharField(max_length=10, choices=TipoOperacion.choices)
    disponible = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Asesor(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True)
    correo = models.EmailField(blank=True)

    def __str__(self):
        return self.nombre


class Cliente(models.Model):
    asesor = models.ForeignKey(Asesor, on_delete=models.PROTECT, related_name="clientes")
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True)
    correo = models.EmailField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class PerfilCliente(models.Model):
    cliente = models.OneToOneField(Cliente, on_delete=models.CASCADE, related_name="perfil")
    foto = models.ImageField(upload_to="perfiles_clientes/", blank=True, null=True)

    def __str__(self):
        return f"Perfil de {self.cliente}"


class Visita(models.Model):
    inmueble = models.ForeignKey(Inmueble, on_delete=models.CASCADE, related_name="visitas")
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="visitas")
    fecha = models.DateTimeField()
    observaciones = models.TextField(blank=True)

    def __str__(self):
        return f"Visita: {self.inmueble} - {self.cliente}"


class Prospecto(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Cita(models.Model):
    titulo = models.CharField(max_length=100)
    objetivo = models.CharField(max_length=100)
    prospectos = models.ManyToManyField(Prospecto, through="AtencionProspecto")


class AtencionProspecto(models.Model):
    prospecto = models.ForeignKey(Prospecto, on_delete=models.CASCADE)
    cita = models.ForeignKey(Cita, on_delete=models.CASCADE)
    rol = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
