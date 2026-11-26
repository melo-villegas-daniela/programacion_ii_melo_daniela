from django.shortcuts import redirect, render

from ..forms import SeguimientoForm
from ..models import ProyectoInmobiliario


def lista(request):
    contexto = {
        "titulo": "Inmobiliaria Horizonte",
        "mensaje": "Administra proyectos de comercialización de propiedades",
        "proyecto_inmobiliarios": ProyectoInmobiliario.objects.order_by("-created_at"),
    }
    return render(request, "proyectos/proyectos.html", contexto)


def seguimiento_create(request):
    if request.method == "POST":
        form = SeguimientoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inmuebles_app:home")
    else:
        form = SeguimientoForm()

    return render(
        request,
        "tasks/seguimiento_form.html",
        {"form": form, "modo": "crear"},
    )
