from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('servicios/', views.todos_servicios, name='todos_servicios'),
    path('mis-anuncios/', views.mis_servicios, name='mis_servicios'), # NUEVA
    path('servicio/<int:servicio_id>/', views.detalle_servicio, name='detalle_servicio'),
    path('crear/', views.crear_servicio, name='crear_servicio'),
    path('editar/<int:servicio_id>/', views.editar_servicio, name='editar_servicio'), # NUEVA
    path('borrar/<int:servicio_id>/', views.borrar_servicio, name='borrar_servicio'), # NUEVA
    
    path('registro/', views.registro, name='registro'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]