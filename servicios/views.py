from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from random import sample

from .models import Servicio
from .forms import ServicioForm, RegistroUsuarioForm

def home(request):
    nuevos_servicios = list(Servicio.objects.filter(
        activo=True,
        fecha_creacion__gte=timezone.now() - timedelta(days=7)
    ))
    if len(nuevos_servicios) > 3:
        nuevos_servicios = sample(nuevos_servicios, 3)

    return render(request, 'servicios/home.html', {
        'nuevos_servicios': nuevos_servicios
    })

def todos_servicios(request):
    servicios = Servicio.objects.filter(activo=True).order_by('-fecha_creacion')
    return render(request, 'servicios/todos_servicios.html', {
        'servicios': servicios
    })

def detalle_servicio(request, servicio_id):
    servicio = get_object_or_404(Servicio, id=servicio_id, activo=True)
    return render(request, 'servicios/detalle_servicio.html', {'servicio': servicio})

# --- VISTA DE REGISTRO ---
def registro(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Loguear automáticamente tras registro
            return redirect('home')
    else:
        form = RegistroUsuarioForm()
    return render(request, 'registration/registro.html', {'form': form})

# --- CREAR SERVICIO (MEJORADO) ---
@login_required
def crear_servicio(request):
    if request.method == 'POST':
        form = ServicioForm(request.POST)
        if form.is_valid():
            servicio = form.save(commit=False)
            
            # 1. Asignar usuario logueado
            servicio.usuario = request.user
            
            # 2. Autocompletar nombre usando el nombre del usuario
            servicio.autor_nombre = request.user.first_name 
            
            # 3. Autocompletar teléfono desde el Perfil
            # (Usamos try por si el perfil no existiera por algun error antiguo)
            try:
                servicio.telefono = request.user.perfil.telefono
            except:
                servicio.telefono = "Sin teléfono"

            servicio.save()
            return redirect('home')
    else:
        form = ServicioForm()

    return render(request, 'servicios/crear_servicio.html', {'form': form})