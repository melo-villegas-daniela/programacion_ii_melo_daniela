from django.urls import path
from catalogo.views.agente_views import (agente_list, agente_create, agente_update, agente_delete) 

urlpatterns = [
    path('agentes/', agente_list, name='agente_list'),
    path('agentes/nueva/', agente_create, name='agente_create'),
    path('agentes/<int:pk>/editar/', agente_update, name='agente_update'),
    path('agentes/<int:pk>/eliminar/', agente_delete, name='agente_delete'),
]