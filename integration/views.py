import requests
from django.shortcuts import render
from django.conf import settings

def consume_api_view(request):
    """
    Vista que consume la API local para obtener las clases del gimnasio.
    Utiliza el método GET de la API.
    """
    classes = []
    error_message = None
    
    try:
        # Consumir la API local
        api_url = 'http://127.0.0.1:8000/api/classes/'
        response = requests.get(api_url, timeout=5)
        
        # Verificar que la respuesta sea exitosa
        if response.status_code == 200:
            classes = response.json()
        else:
            error_message = f"Error al obtener datos de la API. Código: {response.status_code}"
            
    except requests.exceptions.ConnectionError:
        error_message = "No se pudo conectar con la API. Asegúrate de que el servidor esté ejecutándose."
    except requests.exceptions.Timeout:
        error_message = "La solicitud a la API tardó demasiado tiempo."
    except requests.exceptions.RequestException as e:
        error_message = f"Error al consumir la API: {str(e)}"
    except Exception as e:
        error_message = f"Error inesperado: {str(e)}"
    
    context = {
        'classes': classes,
        'error_message': error_message
    }
    
    return render(request, 'integration/class_list.html', context)
