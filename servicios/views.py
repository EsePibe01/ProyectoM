from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from random import sample
from .models import Servicio
from .forms import ServicioForm


def home(request):
    """
    Vista principal: página landing con descripción y 3 anuncios random.
    """
    # Anuncios nuevos (últimos 7 días)
    nuevos_servicios = list(Servicio.objects.filter(
        activo=True,
        fecha_creacion__gte=timezone.now() - timedelta(days=7)
    ))

    # Seleccionamos máximo 3 al azar
    if len(nuevos_servicios) > 3:
        nuevos_servicios = sample(nuevos_servicios, 3)

    return render(request, 'servicios/home.html', {
        'nuevos_servicios': nuevos_servicios
    })


def todos_servicios(request):
    """
    Muestra todos los servicios activos en forma de lista completa.
    """
    servicios = Servicio.objects.filter(activo=True).order_by('-fecha_creacion')
    return render(request, 'servicios/todos_servicios.html', {
        'servicios': servicios
    })


def detalle_servicio(request, servicio_id):
    """
    Vista detalle de un servicio.
    """
    servicio = get_object_or_404(Servicio, id=servicio_id, activo=True)
    return render(request, 'servicios/detalle_servicio.html', {
        'servicio': servicio
    })


@login_required
def crear_servicio(request):
    """
    Permite a un usuario logueado publicar un nuevo servicio.
    """
    if request.method == 'POST':
        form = ServicioForm(request.POST)
        if form.is_valid():
            servicio = form.save(commit=False)
            servicio.usuario = request.user
            servicio.save()
            return redirect('home')
    else:
        form = ServicioForm()

    return render(request, 'servicios/crear_servicio.html', {
        'form': form
    })
