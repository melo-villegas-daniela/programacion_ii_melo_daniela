
from django.urls import path
from . import views

app_name = "inmuebles_app"

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path(
        "sobre_nosotros/",
        views.sobre_nosotros,
        name="sobre_nosotros",
    ),
    path(
        "greeting/<str:nombre>/",
        views.greeting,
        name="greeting",
    ),
    path(
        "destinatario/<str:titulo>/<str:nombre>/<str:cargo>/",
        views.destination,
        name="destinatario",
    ),
    path(
        "area_triangulo/<int:base>/<int:altura>/",
        views.area,
        name="area_triangulo",
    ),
    path(
        "my-first-template/",
        views.my_first_template,
        name="my-first-template",
    ),
    path(
        "leads_like/",
        views.leads_like,
        name="leads_like",
    ),
    path(
        "proyecto_inmobiliarios/",
        views.proyecto_inmobiliario_list,
        name="proyecto_inmobiliario-list",
    ),
    path(
        "proyecto_inmobiliarios/new/",
        views.proyecto_inmobiliario_create,
        name="proyecto_inmobiliario_create",
    ),
    path(
        "seguimientos/new/",
        views.seguimiento_create,
        name="seguimiento_create",
    ),
]
