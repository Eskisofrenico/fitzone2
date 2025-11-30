from django.shortcuts import render
from django.urls import reverse
from django.views.generic import TemplateView
from django.core.mail import send_mail
from django.conf import settings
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
            # Enviar email usando Mailtrap
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            
            full_message = f"Nuevo mensaje de {name} ({email}):\n\n{message}"
            
            try:
                # Enviar email a Mailosaur
                # Mailosaur capturará todos los emails enviados a cualquier dirección
                send_mail(
                    subject=f"Contacto Web: {subject}",
                    message=full_message,
                    from_email=f"{name} <{email}>",  # Email del remitente con nombre
                    recipient_list=['info@fitzonegym.com'],  # Email de destino (Mailosaur lo capturará)
                    fail_silently=False,
                )
                print(f"✅ Email enviado exitosamente desde {email} a info@fitzonegym.com")
            except Exception as e:
                # En caso de error, mostrar mensaje al usuario y registrar el error
                error_msg = f"❌ Error enviando email: {type(e).__name__}: {str(e)}"
                print(error_msg)
                import traceback
                traceback.print_exc()  # Imprimir el traceback completo para debugging
                # Aún así redirigir a éxito para no exponer errores al usuario
                # En producción, podrías agregar logging aquí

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
