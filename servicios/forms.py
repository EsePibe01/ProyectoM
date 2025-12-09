from django import forms
from .models import Servicio

class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        fields = [
            'titulo',
            'descripcion',
            'horario',
            'precio',
            'telefono',
            'autor_nombre'  # nuevo campo
        ]
        widgets = {
            'titulo': forms.TextInput(attrs={'placeholder': 'Nombre del servicio'}),
            'descripcion': forms.Textarea(attrs={'placeholder': 'Descripción detallada'}),
            'horario': forms.TextInput(attrs={'placeholder': 'Ej: Lunes a Viernes 9:00 - 18:00'}),
            'precio': forms.TextInput(attrs={'placeholder': 'Ej: $10.000 por hora'}),
            'telefono': forms.TextInput(attrs={'placeholder': 'Ej: +56912345678'}),
            'autor_nombre': forms.TextInput(attrs={'placeholder': 'Tu nombre o apodo para mostrar'}),
        }
        labels = {
            'titulo': 'Título',
            'descripcion': 'Descripción',
            'horario': 'Horario',
            'precio': 'Precio',
            'telefono': 'Teléfono de contacto',
            'autor_nombre': 'Nombre del autor',
        }
