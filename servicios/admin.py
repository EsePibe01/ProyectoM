from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Servicio, Perfil

# Definir un inline para ver el perfil dentro del usuario
class PerfilInline(admin.StackedInline):
    model = Perfil
    can_delete = False
    verbose_name_plural = 'Perfil de Usuario (Teléfono)'

# Re-registrar el UserAdmin
class UserAdmin(BaseUserAdmin):
    inlines = (PerfilInline,)

# Re-registramos el modelo User
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'usuario', 'autor_nombre', 'telefono', 'fecha_creacion')
    list_filter = ('activo', 'fecha_creacion')

