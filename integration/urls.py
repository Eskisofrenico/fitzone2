from django.urls import path
from . import views

urlpatterns = [
    path('classes/', views.consume_api_view, name='consume_class_list'),
]
