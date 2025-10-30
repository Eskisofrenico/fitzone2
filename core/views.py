from django.shortcuts import render
from django.urls import reverse
from django.views.generic import TemplateView
from .forms import ContactForm


def home(request):
    """Vista para la página de inicio"""
    context = {}
    return render(request, 'core/home.html', context)


def about(request):
    """Vista para la página Quiénes Somos"""
    context = {}
    return render(request, 'core/about.html', context)


def faq(request):
    """Vista para la página de Preguntas Frecuentes"""
    context = {}
    return render(request, 'core/faq.html', context)


def gallery(request):
    """Vista para la página de Galería"""
    context = {}
    return render(request, 'core/gallery.html', context)


def contact(request):
    """Vista para la página de Contacto con formulario"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Aquí podrías enviar el email. En esta versión solo mostramos página de éxito.
            return render(
                request,
                'core/contact_success.html',
                {
                    'redirect_url': reverse('core:home'),
                    'delay_seconds': 5,
                },
            )
    else:
        form = ContactForm()
    
    context = {'form': form}
    return render(request, 'core/contact.html', context)


def custom_404(request, exception):
    """Vista personalizada para error 404"""
    return render(request, '404.html', status=404)


def debug_404(request):
    """Renderiza el 404 personalizado sin necesidad de poner DEBUG=False."""
    return render(request, '404.html', status=404)
