from django import forms
from django.contrib.auth.models import User
from .models import Servicio, Perfil, FotoGaleria

class RegistroUsuarioForm(forms.ModelForm):
    nombre = forms.CharField(max_length=100, required=True, label="Nombre Completo")
    telefono = forms.CharField(max_length=20, required=True, label="Teléfono")
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, label="Contraseña")

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        help_texts = {'username': ''}

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        user.first_name = self.cleaned_data['nombre']
        if commit:
            user.save()
            if hasattr(user, 'perfil'):
                user.perfil.telefono = self.cleaned_data['telefono']
                user.perfil.save()
        return user

class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        fields = ['titulo', 'categoria', 'descripcion', 'imagen', 'horario', 'precio']
        widgets = {
            'titulo': forms.TextInput(attrs={'placeholder': 'Ej: Vendo bicicleta'}),
            'descripcion': forms.Textarea(attrs={'placeholder': 'Detalles...'}),
            'horario': forms.TextInput(attrs={'placeholder': 'Ej: L-V 9-18hrs'}),
            'precio': forms.TextInput(attrs={'placeholder': 'Ej: $50.000'}),
        }

# --- NUEVOS FORMULARIOS ---
class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['imagen_perfil', 'imagen_portada', 'titulo', 'biografia', 'ubicacion', 'telefono', 'link_web']
        labels = {
            'titulo': 'Título o Profesión',
            'imagen_perfil': 'Avatar',
            'imagen_portada': 'Banner de Fondo',
            'link_web': 'Sitio Web / Red Social'
        }
        widgets = {
            'biografia': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Cuéntanos sobre ti...'}),
            'titulo': forms.TextInput(attrs={'placeholder': 'Ej: Desarrollador Web'}),
        }

class FotoGaleriaForm(forms.ModelForm):
    class Meta:
        model = FotoGaleria
        fields = ['imagen', 'descripcion']
        widgets = {
            'descripcion': forms.TextInput(attrs={'placeholder': 'Descripción corta'}),
        }