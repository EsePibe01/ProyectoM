from django.contrib import admin
from .models import Servicio

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = (
        'titulo',
        'usuario',
        'precio',
        'horario',
        'telefono',
        'activo',
        'fecha_creacion'
    )
    list_filter = ('activo', 'fecha_creacion')
    search_fields = ('titulo', 'descripcion')

