from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('servicios/', views.todos_servicios, name='todos_servicios'),
    path('servicio/<int:servicio_id>/', views.detalle_servicio, name='detalle_servicio'),
    path('crear/', views.crear_servicio, name='crear_servicio'),
]
