def gym_info(request):
    """
    Context processor personalizado para variables globales del gimnasio.
    Disponible en todos los templates.
    """
    # Importamos dentro de la función para evitar importaciones circulares
    from classes.models import GymClass, Instructor
    
    return {
        'gym_name': 'FitZone Gym',
        'gym_phone': '+52 55 1234 5678',
        'gym_email': 'info@fitzonegym.com',
        'gym_address': 'Av. Reforma 123, CDMX, México',
        'gym_schedule': 'Lunes a Viernes: 6:00 AM - 10:00 PM | Sábados y Domingos: 8:00 AM - 8:00 PM',
        'total_classes': GymClass.objects.count(),
        'total_instructors': Instructor.objects.count(),
        'social_media': {
            'facebook': 'https://www.facebook.com/fitzonegym',
            'instagram': 'https://www.instagram.com/fitzonegym',
            'youtube': 'https://www.youtube.com/fitzonegym',
            'whatsapp': 'https://wa.me/525512345678',
        }
    }
