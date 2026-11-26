from django import forms
from catalogo.models import TipoInmueble

class TipoInmuebleForm(forms.ModelForm):
    class Meta:
        model = TipoInmueble
        fields = ['nombre', 'descripcion']
    
