from django.urls import path
from .views import ClassApiView

urlpatterns = [
    path('classes/', ClassApiView.as_view(), name='class_api_list'),
]
