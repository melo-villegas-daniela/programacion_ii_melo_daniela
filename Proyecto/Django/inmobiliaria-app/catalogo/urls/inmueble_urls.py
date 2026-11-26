from django.urls import path
from catalogo.views.inmueble_views import create_inmueble, inmueble_list, update_inmueble, delete_inmueble

urlpatterns = [
    path('inmuebles/', inmueble_list, name='inmueble_list'),
    path('inmuebles/crear/', create_inmueble, name='create_inmueble'),
    path('inmuebles/<int:pk>/editar/', update_inmueble, name='update_inmueble'),
    path('inmuebles/<int:pk>/eliminar/', delete_inmueble, name='delete_inmueble'),
]