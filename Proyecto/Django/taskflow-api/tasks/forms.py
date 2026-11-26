from django import forms
from .models import ProyectoInmobiliario, Seguimiento


class SeguimientoForm(forms.ModelForm):
    class Meta:
        model = Seguimiento
        fields = ["proyecto", "titulo", "descripcion", "estado", "fecha_limite"]
        widgets = {
            "fecha_limite": forms.DateInput(attrs={"type": "date"}),
            "descripcion": forms.Textarea(attrs={"rows": 4}),
        }


class ProyectoInmobiliarioForm(forms.ModelForm):
    class Meta:
        model = ProyectoInmobiliario
        fields = ["nombre", "descripcion"]
        widgets = {
            "descripcion": forms.Textarea(attrs={"rows": 4}),
        }
