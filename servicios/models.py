from django.db import models 
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

class Servicio(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()

    horario = models.CharField(max_length=100)
    precio = models.CharField(max_length=50)
    telefono = models.CharField(max_length=20)

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="servicios"
    )

    autor_nombre = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Nombre que se mostrará como autor del servicio"
    )

    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def es_nuevo(self):
        return self.fecha_creacion >= timezone.now() - timedelta(days=7)

    def __str__(self):
        return self.titulo

