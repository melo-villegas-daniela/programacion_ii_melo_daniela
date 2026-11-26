from django.db.models import Q
from django.shortcuts import render, redirect
from catalogo.models.tipo_inmueble import TipoInmueble
from catalogo.models.inmueble import Inmueble
from catalogo.form.inmueble_form import InmuebleForm
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required('catalogo.view_inmueble', raise_exception=True)
def inmueble_list(request):
    pista = request.GET.get('pista', '').strip()
    tipo_inmueble_id = request.GET.get('tipo_inmueble', '').strip()
    inmuebles= Inmueble.objects.select_related('tipo_inmueble').all()
    if pista:
        inmuebles = inmuebles.filter(
                    Q(titulo__icontains=pista) |
                    Q(agente__icontains=pista) |
                    Q(tipo_inmueble__nombre__icontains=pista)
        )
    if tipo_inmueble_id:
        inmuebles = inmuebles.filter(tipo_inmueble_id=tipo_inmueble_id)
    tipos_inmueble = TipoInmueble.objects.all()
    contexto = {
        'inmuebles': inmuebles,
        'tipos_inmueble': tipos_inmueble,
        'pista': pista,
        'tipo_inmueble_id': tipo_inmueble_id,
    }
    return render(request, 'catalogo/inmuebles/inmueble_list.html', contexto)

@login_required
@permission_required('catalogo.add_inmueble', raise_exception=True)
def create_inmueble(request):
    if request.method == 'POST':
        form = InmuebleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inmueble_list')
    else:
        form = InmuebleForm()
    return render(request, 'catalogo/inmuebles/formulario.html', {'form': form})

@login_required
@permission_required('catalogo.change_inmueble', raise_exception=True)
def update_inmueble(request, pk):
    inmueble = Inmueble.objects.get(pk=pk)
    if request.method == 'POST':
        form = InmuebleForm(request.POST, instance=inmueble)
        if form.is_valid():
            form.save()
            return redirect('inmueble_list')
    else:
        form = InmuebleForm(instance=inmueble)
    return render(request, 'catalogo/inmuebles/formulario.html', {'form': form})

@login_required
@permission_required('catalogo.delete_inmueble', raise_exception=True)
def delete_inmueble(request, pk):
    inmueble = Inmueble.objects.get(pk=pk)
    if request.method == 'POST':
        inmueble.delete()
        return redirect('inmueble_list')
    return render(request, 'catalogo/inmuebles/inmueble_confirm_delete.html', {'inmueble': inmueble})
