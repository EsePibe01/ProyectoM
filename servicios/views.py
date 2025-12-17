from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.utils import timezone
from django.db.models import Q
from datetime import timedelta
from random import sample

from .models import Servicio, Perfil, FotoGaleria
from .forms import ServicioForm, RegistroUsuarioForm, PerfilForm, FotoGaleriaForm

def home(request):
    nuevos_servicios = list(Servicio.objects.filter(
        activo=True,
        fecha_creacion__gte=timezone.now() - timedelta(days=7)
    ))
    if len(nuevos_servicios) > 3:
        nuevos_servicios = sample(nuevos_servicios, 3)
    return render(request, 'servicios/home.html', {'nuevos_servicios': nuevos_servicios})

def todos_servicios(request):
    query = request.GET.get('q')
    categoria = request.GET.get('categoria')
    servicios = Servicio.objects.filter(activo=True).order_by('-fecha_creacion')

    if query:
        servicios = servicios.filter(Q(titulo__icontains=query) | Q(descripcion__icontains=query))
    if categoria:
        servicios = servicios.filter(categoria=categoria)

    return render(request, 'servicios/todos_servicios.html', {'servicios': servicios})

def detalle_servicio(request, servicio_id):
    servicio = get_object_or_404(Servicio, id=servicio_id, activo=True)
    return render(request, 'servicios/detalle_servicio.html', {'servicio': servicio})

def registro(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegistroUsuarioForm()
    return render(request, 'registration/registro.html', {'form': form})

@login_required
def crear_servicio(request):
    if request.method == 'POST':
        form = ServicioForm(request.POST, request.FILES) 
        if form.is_valid():
            servicio = form.save(commit=False)
            servicio.usuario = request.user
            servicio.autor_nombre = request.user.first_name 
            try:
                servicio.telefono = request.user.perfil.telefono
            except:
                servicio.telefono = "Sin teléfono"
            servicio.save()
            return redirect('home')
    else:
        form = ServicioForm()
    return render(request, 'servicios/crear_servicio.html', {'form': form, 'titulo_pag': 'Publicar nuevo servicio'})

@login_required
def mis_servicios(request):
    servicios = Servicio.objects.filter(usuario=request.user, activo=True).order_by('-fecha_creacion')
    return render(request, 'servicios/mis_servicios.html', {'servicios': servicios})

@login_required
def editar_servicio(request, servicio_id):
    servicio = get_object_or_404(Servicio, id=servicio_id, usuario=request.user)
    if request.method == 'POST':
        form = ServicioForm(request.POST, request.FILES, instance=servicio)
        if form.is_valid():
            form.save()
            return redirect('mis_servicios')
    else:
        form = ServicioForm(instance=servicio)
    return render(request, 'servicios/crear_servicio.html', {'form': form, 'titulo_pag': 'Editar Servicio'})

@login_required
def borrar_servicio(request, servicio_id):
    servicio = get_object_or_404(Servicio, id=servicio_id, usuario=request.user)
    if request.method == 'POST':
        servicio.delete()
        return redirect('mis_servicios')
    return render(request, 'servicios/confirmar_borrar.html', {'servicio': servicio})

# --- VISTAS DE PERFIL ---

def ver_perfil(request, username):
    usuario_perfil = get_object_or_404(User, username=username)
    perfil, created = Perfil.objects.get_or_create(usuario=usuario_perfil)
    
    servicios = Servicio.objects.filter(usuario=usuario_perfil, activo=True).order_by('-fecha_creacion')
    galeria = perfil.fotos_galeria.all().order_by('-fecha_subida')

    return render(request, 'servicios/perfil.html', {
        'usuario_perfil': usuario_perfil,
        'perfil': perfil,
        'servicios': servicios,
        'galeria': galeria
    })

@login_required
def editar_perfil(request):
    perfil, created = Perfil.objects.get_or_create(usuario=request.user)
    if request.method == 'POST':
        form = PerfilForm(request.POST, request.FILES, instance=perfil)
        if form.is_valid():
            form.save()
            return redirect('ver_perfil', username=request.user.username)
    else:
        form = PerfilForm(instance=perfil)
    return render(request, 'servicios/editar_perfil.html', {'form': form})

@login_required
def agregar_foto_galeria(request):
    if request.method == 'POST':
        form = FotoGaleriaForm(request.POST, request.FILES)
        if form.is_valid():
            foto = form.save(commit=False)
            foto.perfil = request.user.perfil
            foto.save()
    return redirect('ver_perfil', username=request.user.username)

@login_required
def borrar_foto_galeria(request, foto_id):
    foto = get_object_or_404(FotoGaleria, id=foto_id, perfil__usuario=request.user)
    foto.delete()
    return redirect('ver_perfil', username=request.user.username)