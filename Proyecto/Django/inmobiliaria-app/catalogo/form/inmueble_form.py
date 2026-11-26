from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from catalogo.models import Inmueble

class InmuebleForm(forms.ModelForm):
    class Meta:
        model = Inmueble
        fields = ['titulo','fecha_publicacion', 'tipo_inmueble', 'codigo_propiedad']
    widgets = {
        'titulo': forms.TextInput(attrs={'class': 'form-control'}),
        'fecha_publicacion': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        'tipo_inmueble': forms.Select(attrs={'class': 'form-control'}),
        'codigo_propiedad': forms.TextInput(attrs={'class': 'form-control'}),   
    }

    def clean_titulo(self):
        titulo = self.cleaned_data.get('titulo')
        if titulo:
            titulo = titulo.strip()
        if not titulo:
            raise ValidationError('El título no puede estar vacio')
        return titulo

    def clean_fecha_publicacion(self):
        fecha_publicacion = self.cleaned_data.get('fecha_publicacion')
        if fecha_publicacion and fecha_publicacion > timezone.localdate():
            raise ValidationError('La fecha de publicación no puede ser futura.')
        return fecha_publicacion

    def clean_codigo_propiedad(self):
        codigo_propiedad = self.cleaned_data.get('codigo_propiedad')
        if not codigo_propiedad:
            return codigo_propiedad
        if (len(codigo_propiedad) != 13 
            or not codigo_propiedad.isascii()
            or not codigo_propiedad.isdigit()):
            raise ValidationError('El Código de propiedad debe contener exactamente 13 dígitos numéricos.')
        return codigo_propiedad