from django.db import models

class Agente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"
    class Meta:
        verbose_name = "Agente"
        verbose_name_plural = "Agentes"
        ordering = ['apellido', 'nombre']