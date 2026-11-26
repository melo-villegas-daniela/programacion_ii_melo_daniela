
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('catalogo.urls.home_urls')),
    path('admin/', admin.site.urls),
    path('catalogo/tipos_inmueble/', include('catalogo.urls.tipo_inmueble_urls')),
    path('catalogo/', include('catalogo.urls.inmueble_urls')),
    path('catalogo/', include('catalogo.urls.agente_urls')),
    path('cuentas/', include('catalogo.urls.authentication_urls')),

]
