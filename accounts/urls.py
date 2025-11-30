from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('registro/gestor/', views.register_manager, name='register_manager'),
    path('registro/cliente/', views.register_client, name='register_client'),
]
