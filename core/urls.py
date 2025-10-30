from django.urls import path
from .views import home, about, faq, gallery, contact, debug_404

app_name = 'core'

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('faq/', faq, name='faq'),
    path('gallery/', gallery, name='gallery'),
    path('contact/', contact, name='contact'),
    # Ruta solo para demo del 404 con DEBUG=True
    path('debug-404/', debug_404, name='debug_404'),
]

