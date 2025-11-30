"""
Script para probar el método GET de la API
Ejecutar con: python test_api_get.py
"""
import requests

print("\n" + "="*60)
print("PRUEBA: API GET - Obtener Clases")
print("="*60 + "\n")

api_url = 'http://127.0.0.1:8000/api/classes/'

try:
    print(f"Haciendo peticion GET a: {api_url}")
    response = requests.get(api_url, timeout=5)
    
    print(f"Codigo de respuesta: {response.status_code}")
    
    if response.status_code == 200:
        classes = response.json()
        print(f"\nTotal de clases encontradas: {len(classes)}")
        
        if classes:
            print("\n" + "-"*60)
            for i, gym_class in enumerate(classes, 1):
                print(f"\nClase #{i}")
                print(f"   ID: {gym_class.get('id')}")
                print(f"   Nombre: {gym_class.get('name')}")
                print(f"   Descripcion: {gym_class.get('description', '')[:50]}...")
                print(f"   Instructor: {gym_class.get('instructor')}")
                print(f"   Horario: {gym_class.get('schedule')}")
                print(f"   Capacidad: {gym_class.get('capacity')}")
                print(f"   Duracion: {gym_class.get('duration')} min")
            print("-"*60)
        else:
            print("\nNo hay clases en la base de datos")
            print("   Crea algunas clases desde el admin de Django")
        
        print("\nMetodo GET funcionando correctamente")
        
    else:
        print(f"\nError: Codigo de respuesta {response.status_code}")
        print(f"   Respuesta: {response.text}")
        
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

print("\n" + "="*60 + "\n")

