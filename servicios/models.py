from django.db import models 
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from datetime import timedelta

# --- MODELO PERFIL (Actualizado) ---
class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    telefono = models.CharField(max_length=20, help_text="Teléfono de contacto", blank=True, null=True)
    
    # Nuevos campos estilo Steam/LinkedIn
    imagen_perfil = models.ImageField(upload_to='perfiles/avatars/', blank=True, null=True)
    imagen_portada = models.ImageField(upload_to='perfiles/portadas/', blank=True, null=True)
    titulo = models.CharField(max_length=100, blank=True, help_text="Ej: 'Maestro Carpintero', 'Gamer'")
    biografia = models.TextField(blank=True, max_length=500)
    ubicacion = models.CharField(max_length=100, blank=True, help_text="Ej: Santiago, Chile")
    link_web = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"Perfil de {self.usuario.username}"

@receiver(post_save, sender=User)
def asegurar_perfil_usuario(sender, instance, **kwargs):
    Perfil.objects.get_or_create(usuario=instance)

# --- MODELO GALERÍA DE USUARIO (Nuevo) ---
class FotoGaleria(models.Model):
    perfil = models.ForeignKey(Perfil, on_delete=models.CASCADE, related_name='fotos_galeria')
    imagen = models.ImageField(upload_to='perfiles/galeria/')
    descripcion = models.CharField(max_length=100, blank=True)
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Foto de {self.perfil.usuario.username}"

# --- MODELO SERVICIO (Sin cambios) ---
class Servicio(models.Model):
    CATEGORIAS = [
        ('venta', 'Ventas'),
        ('servicio', 'Servicios'),
        ('evento', 'Eventos'),
        ('empleo', 'Empleos'),
        ('otro', 'Otros'),
    ]

    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, default='servicio')
    imagen = models.ImageField(upload_to='servicios_img/', blank=True, null=True)
    
    horario = models.CharField(max_length=100)
    precio = models.CharField(max_length=50)
    telefono = models.CharField(max_length=20)
    autor_nombre = models.CharField(max_length=100, blank=True, null=True)

    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="servicios")
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def es_nuevo(self):
        return self.fecha_creacion >= timezone.now() - timedelta(days=7)

    def __str__(self):
        return self.titulo
