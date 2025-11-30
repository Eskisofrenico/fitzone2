"""
Script para probar el método POST de la API
Ejecutar con: python test_api_post.py
"""
import requests
import os
import django

# Configurar Django para acceder a la base de datos
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fitzone_project.settings')
django.setup()

from classes.models import Instructor

print("\n" + "="*60)
print("PRUEBA: API POST - Crear Nueva Clase")
print("="*60 + "\n")

api_url = 'http://127.0.0.1:8000/api/classes/'

# Obtener un instructor válido de la base de datos
print("Buscando instructores en la base de datos...\n")
try:
    instructor = Instructor.objects.first()
    if instructor:
        print(f"Instructor encontrado:")
        print(f"   ID: {instructor.id}")
        print(f"   Nombre: {instructor.name}")
        print(f"   Especializacion: {instructor.specialization}\n")
        instructor_id = instructor.id
    else:
        print("No hay instructores en la base de datos")
        print("   Ejecuta: python crear_datos_prueba.py")
        exit(1)
except Exception as e:
    print(f"Error al buscar instructor: {e}")
    print("   Usando ID 1 por defecto (puede fallar)\n")
    instructor_id = 1

# Datos de la nueva clase
new_class = {
    "name": "Clase de Prueba API",
    "description": "Esta es una clase creada mediante la API para pruebas",
    "instructor_id": instructor_id,
    "schedule": "Lunes y Viernes 5:00 PM",
    "capacity": 15,
    "duration": 45
}

print("Datos de la nueva clase:")
for key, value in new_class.items():
    print(f"   {key}: {value}")

try:
    print(f"\nHaciendo peticion POST a: {api_url}")
    response = requests.post(api_url, json=new_class, timeout=5)
    
    print(f"Codigo de respuesta: {response.status_code}")
    
    if response.status_code == 201:
        result = response.json()
        print("\nClase creada exitosamente!")
        print(f"   ID de la nueva clase: {result.get('id')}")
        print(f"   Mensaje: {result.get('message')}")
        
        # Verificar que la clase se creó haciendo un GET
        print("\nVerificando con GET...")
        get_response = requests.get(api_url, timeout=5)
        if get_response.status_code == 200:
            classes = get_response.json()
            created_class = next((c for c in classes if c['id'] == result.get('id')), None)
            if created_class:
                print("Clase verificada en la base de datos:")
                print(f"   Nombre: {created_class['name']}")
                print(f"   Instructor: {created_class['instructor']}")
                
    elif response.status_code == 400:
        print("\nError 400 - Datos faltantes o invalidos:")
        print(f"   {response.json()}")
        
    elif response.status_code == 404:
        print("\nError 404 - Instructor no encontrado:")
        print(f"   {response.json()}")
        print("\nSolucion:")
        print("   Crea un instructor en el admin de Django primero")
        print("   O cambia 'instructor_id' a un ID valido")
        
    else:
        print(f"\nError: Codigo de respuesta {response.status_code}")
        print(f"   Respuesta: {response.json()}")
        
except requests.exceptions.ConnectionError:
    print("\nError de conexion:")
    print("   No se pudo conectar con la API")
    print("   Esta el servidor corriendo?")
    print("   Ejecuta: python manage.py runserver")
    
except requests.exceptions.Timeout:
    print("\nError de timeout:")
    print("   La peticion tardo demasiado")
    
except Exception as e:
    print(f"\nError inesperado: {str(e)}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60 + "\n")

