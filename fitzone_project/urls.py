"""
URL configuration for fitzone_project project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', include('core.urls')),
    path('classes/', include('classes.urls')),
    path('api/', include('api.urls')),
    path('integration/', include('integration.urls')),
]

# Handler 404 personalizado
handler404 = 'core.views.custom_404'

# Configuración para servir archivos estáticos en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
