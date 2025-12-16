from django.db import models 
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from datetime import timedelta

# --- MODELO PERFIL ---
class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    telefono = models.CharField(max_length=20, help_text="Teléfono de contacto para tus anuncios", blank=True, null=True)

    def __str__(self):
        return f"Perfil de {self.usuario.username}"

# --- SEÑAL UNIFICADA (SOLUCIÓN AL ERROR) ---
@receiver(post_save, sender=User)
def asegurar_perfil_usuario(sender, instance, **kwargs):
    """
    Esta función se ejecuta cada vez que se guarda un usuario.
    Usa 'get_or_create' para:
    1. Si el perfil NO existe (usuario antiguo o nuevo), lo crea.
    2. Si el perfil YA existe, lo obtiene (y no da error).
    """
    Perfil.objects.get_or_create(usuario=instance)


# --- MODELO SERVICIO ---
class Servicio(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    horario = models.CharField(max_length=100)
    precio = models.CharField(max_length=50)
    
    # Datos de contacto automáticos
    telefono = models.CharField(max_length=20) 
    autor_nombre = models.CharField(max_length=100, blank=True, null=True)

    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="servicios")
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def es_nuevo(self):
        return self.fecha_creacion >= timezone.now() - timedelta(days=7)

    def __str__(self):
        return self.titulo

