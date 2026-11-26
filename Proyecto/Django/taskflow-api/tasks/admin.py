from django.contrib import admin
from .models import (
    ProyectoInmobiliario, Seguimiento, Inmueble, Asesor,
    Cliente, PerfilCliente, Visita, Prospecto, Cita, AtencionProspecto
)


@admin.register(ProyectoInmobiliario)
class ProyectoInmobiliarioAdmin(admin.ModelAdmin):
    list_display = ("nombre", "created_at")
    search_fields = ("nombre",)


@admin.register(Seguimiento)
class SeguimientoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "proyecto", "estado", "fecha_limite")
    list_filter = ("estado", "proyecto")
    search_fields = ("titulo", "descripcion")


@admin.register(Inmueble)
class InmuebleAdmin(admin.ModelAdmin):
    list_display = ("nombre", "tipo_inmueble", "ubicacion", "precio", "operacion", "disponible")
    list_filter = ("tipo_inmueble", "operacion", "disponible")
    search_fields = ("nombre", "ubicacion")


admin.site.register([Asesor, Cliente, PerfilCliente, Visita, Prospecto, Cita, AtencionProspecto])
