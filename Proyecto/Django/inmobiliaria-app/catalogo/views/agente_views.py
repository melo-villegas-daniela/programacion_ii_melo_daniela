from django.shortcuts import render, redirect
from django.contrib import messages
from catalogo.form.agente_form import AgenteForm
from catalogo.models import Agente
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required('catalogo.view_agente', raise_exception=True)
def agente_list(request):
    agentes = Agente.objects.all()
    return render(request, 'catalogo/agentes/agente_list.html', {'agentes': agentes})

@login_required
@permission_required('catalogo.add_agente', raise_exception=True)
def agente_create(request):
    if request.method == 'POST':
        form = AgenteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Agente creado exitosamente.')
            return redirect('agente_list')
    else:
        form = AgenteForm()
    return render(request, 'catalogo/agentes/formulario.html', {'form': form})

@login_required
@permission_required('catalogo.change_agente', raise_exception=True)
def agente_update(request, pk):
    agente = Agente.objects.get(pk=pk)
    if request.method == 'POST':
        form = AgenteForm(request.POST, instance=agente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Agente actualizado exitosamente.')
            return redirect('agente_list')
    else:
        form = AgenteForm(instance=agente)
    return render(request, 'catalogo/agentes/formulario.html', {'form': form})

@login_required
@permission_required('catalogo.delete_agente', raise_exception=True)
def agente_delete(request, pk):
    agente = Agente.objects.get(pk=pk)
    if request.method == 'POST':
        agente.delete()
        messages.success(request, 'Agente eliminado exitosamente.')
        return redirect('agente_list')
    return render(request, 'catalogo/agentes/agente_confirm_delete.html', {'agente': agente})