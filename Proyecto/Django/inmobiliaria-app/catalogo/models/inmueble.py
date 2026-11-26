from django.db import models

from catalogo.models.agente import Agente
from .tipo_inmueble import TipoInmueble

class Inmueble(models.Model):
    titulo = models.CharField(max_length=200)
    fecha_publicacion = models.DateField()
    tipo_inmueble = models.ForeignKey(TipoInmueble, on_delete=models.PROTECT)
    codigo_propiedad = models.CharField(max_length=100)
    agente = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name_plural = 'Inmuebles'
        verbose_name = 'Inmueble'
        ordering = ['titulo']