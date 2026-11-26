from django.urls import path
from catalogo.views.tipo_inmueble_views import (tipo_inmueble_list, tipo_inmueble_create, tipo_inmueble_update, tipo_inmueble_delete) 

urlpatterns = [
    path('tipos_inmueble/', tipo_inmueble_list, name='tipo_inmueble_list'),
    path('tipos_inmueble/nueva/', tipo_inmueble_create, name='tipo_inmueble_create'),
    path('tipos_inmueble/<int:pk>/editar/', tipo_inmueble_update, name='tipo_inmueble_update'),
    path('tipos_inmueble/<int:pk>/eliminar/', tipo_inmueble_delete, name='tipo_inmueble_delete'),
]