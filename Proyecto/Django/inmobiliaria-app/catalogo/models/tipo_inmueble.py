from django.db import models

class TipoInmueble(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name_plural = "tipos_inmueble"
        verbose_name = "tipo_inmueble"
        ordering = ['nombre']