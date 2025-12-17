from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('servicios/', views.todos_servicios, name='todos_servicios'),
    path('mis-anuncios/', views.mis_servicios, name='mis_servicios'),
    path('servicio/<int:servicio_id>/', views.detalle_servicio, name='detalle_servicio'),
    path('crear/', views.crear_servicio, name='crear_servicio'),
    path('editar/<int:servicio_id>/', views.editar_servicio, name='editar_servicio'),
    path('borrar/<int:servicio_id>/', views.borrar_servicio, name='borrar_servicio'),
    
    # Rutas de Perfil
    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
    path('perfil/foto/agregar/', views.agregar_foto_galeria, name='agregar_foto_galeria'),
    path('perfil/foto/borrar/<int:foto_id>/', views.borrar_foto_galeria, name='borrar_foto_galeria'),
    path('perfil/<str:username>/', views.ver_perfil, name='ver_perfil'),

    path('registro/', views.registro, name='registro'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]