from django import forms
from django.contrib.auth.models import User
from .models import Servicio

# --- Formulario de Registro de Usuario ---
class RegistroUsuarioForm(forms.ModelForm):
    nombre = forms.CharField(max_length=100, required=True, label="Nombre Completo")
    telefono = forms.CharField(max_length=20, required=True, label="Teléfono (para tus anuncios)")
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, label="Contraseña")

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        help_texts = {'username': ''}

    def save(self, commit=True):
        # Guardamos el usuario
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        user.first_name = self.cleaned_data['nombre'] # Usamos first_name para el nombre real
        if commit:
            user.save()
            # Guardamos el teléfono en el perfil
            if hasattr(user, 'perfil'):
                user.perfil.telefono = self.cleaned_data['telefono']
                user.perfil.save()
        return user

# --- Formulario de Servicio (Simplificado) ---
class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        # YA NO pedimos telefono ni autor_nombre, se ponen solos
        fields = ['titulo', 'descripcion', 'horario', 'precio']
        widgets = {
            'titulo': forms.TextInput(attrs={'placeholder': 'Ej: Clases de Guitarra'}),
            'descripcion': forms.Textarea(attrs={'placeholder': 'Detalla tu servicio...'}),
            'horario': forms.TextInput(attrs={'placeholder': 'Ej: Lunes a Viernes 9-18hrs'}),
            'precio': forms.TextInput(attrs={'placeholder': 'Ej: $10.000 la hora'}),
        }