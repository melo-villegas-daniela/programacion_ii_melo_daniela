
from django.shortcuts import redirect, render
from django.http import HttpResponse

from .forms import ProyectoInmobiliarioForm, SeguimientoForm
from .models import ProyectoInmobiliario


def home(request):
    return render(request, "tasks/home.html", {
        "titulo": "Inmobiliaria Horizonte",
        "mensaje": "Encuentra, publica y administra propiedades inmobiliarias",
    })


def register(request):
    return HttpResponse("Registro de usuarios")


def sobre_nosotros(request):
    return HttpResponse(
        "<h1>Estás ante un gran desarrollador</h1>"
    )


def greeting(request, nombre):
    return HttpResponse(f"Hola, {nombre}, bienvenido")


def destination(request, titulo, nombre, cargo):
    return HttpResponse(
        f"Bienvenido: {titulo} {nombre}, su cargo es {cargo}"
    )


def area(request, base, altura):
    return HttpResponse(
        f"El área del triángulo: {base * altura / 2}"
    )


def my_first_template(request):
    contexto = {
        "titulo": "Inmobiliaria Horizonte",
        "mensaje": "Encuentra, publica y administra propiedades inmobiliarias",
    }
    return render(
        request,
        "tasks/my-firts-template.html",
        contexto,
    )


def leads_like(request):
    contexto = {
        "titulo": "Asesor inmobiliario",
        "nombre": "Daniela Alejandra",
        "apellido": "Melo Villegas",
    }
    return render(request, "leads/leads_like.html", contexto)


def proyecto_inmobiliario_list(request):
    contexto = {
        "titulo": "Inmobiliaria Horizonte",
        "mensaje": "Encuentra, publica y administra propiedades inmobiliarias",
        "proyecto_inmobiliarios": ProyectoInmobiliario.objects.order_by("-created_at"),
    }
    return render(request, "proyectos/proyectos.html", contexto)


def seguimiento_create(request):
    if request.method == "POST":
        form = SeguimientoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inmuebles_app:proyecto_inmobiliario-list")
    else:
        form = SeguimientoForm()

    return render(
        request,
        "tasks/seguimiento_form.html",
        {"form": form, "modo": "crear"},
    )


def proyecto_inmobiliario_create(request):
    if request.method == "POST":
        form = ProyectoInmobiliarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inmuebles_app:proyecto_inmobiliario-list")
    else:
        form = ProyectoInmobiliarioForm()

    return render(
        request,
        "proyectos/proyecto_form.html",
        {"form": form, "modo": "crear"},
    )
