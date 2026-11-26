from django.shortcuts import render, redirect
from django.contrib import messages
from catalogo.form.tipo_inmueble_form import TipoInmuebleForm
from catalogo.models import TipoInmueble
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required('catalogo.view_tipo_inmueble', raise_exception=True)
def tipo_inmueble_list(request):
    tipos_inmueble = TipoInmueble.objects.all()
    return render(request, 'catalogo/tipos_inmueble/tipo_inmueble_list.html', {'tipos_inmueble': tipos_inmueble})

@login_required
@permission_required('catalogo.add_tipo_inmueble', raise_exception=True)
def tipo_inmueble_create(request):
    if request.method == 'POST':
        form = TipoInmuebleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría creada exitosamente.')
            return redirect('tipo_inmueble_list')
    else:
        form = TipoInmuebleForm()
    return render(request, 'catalogo/tipos_inmueble/formulario.html', {'form': form})

@login_required
@permission_required('catalogo.change_tipo_inmueble', raise_exception=True)
def tipo_inmueble_update(request, pk):
    tipo_inmueble = TipoInmueble.objects.get(pk=pk)
    if request.method == 'POST':
        form = TipoInmuebleForm(request.POST, instance=tipo_inmueble)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría actualizada exitosamente.')
            return redirect('tipo_inmueble_list')
    else:
        form = TipoInmuebleForm(instance=tipo_inmueble)
    return render(request, 'catalogo/tipos_inmueble/formulario.html', {'form': form})

@login_required
@permission_required('catalogo.delete_tipo_inmueble', raise_exception=True)
def tipo_inmueble_delete(request, pk):
    tipo_inmueble = TipoInmueble.objects.get(pk=pk)
    if request.method == 'POST':
        tipo_inmueble.delete()
        messages.success(request, 'Categoría eliminada exitosamente.')
        return redirect('tipo_inmueble_list')
    return render(request, 'catalogo/tipos_inmueble/tipo_inmueble_confirm_delete.html', {'tipo_inmueble': tipo_inmueble})