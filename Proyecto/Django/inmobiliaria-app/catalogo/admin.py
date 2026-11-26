from django.contrib import admin
from .models import Agente, Inmueble, TipoInmueble


@admin.register(Inmueble)
class InmuebleAdmin(admin.ModelAdmin):
    list_display = ("titulo", "tipo_inmueble", "agente", "codigo_propiedad")
    list_filter = ("tipo_inmueble",)
    search_fields = ("titulo", "agente", "codigo_propiedad")


@admin.register(Agente)
class AgenteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido", "nacionalidad")
    search_fields = ("nombre", "apellido")


@admin.register(TipoInmueble)
class TipoInmuebleAdmin(admin.ModelAdmin):
    list_display = ("nombre",)
    search_fields = ("nombre",)
