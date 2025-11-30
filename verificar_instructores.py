"""
Script para verificar instructores en la base de datos
Ejecutar con: python verificar_instructores.py
"""
import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fitzone_project.settings')
django.setup()

from classes.models import Instructor, GymClass

print("\n" + "="*60)
print("VERIFICACION DE INSTRUCTORES Y CLASES")
print("="*60 + "\n")

# Verificar instructores
instructors = Instructor.objects.all()
print(f"Total de instructores: {instructors.count()}")

if instructors.exists():
    print("\nInstructores disponibles:\n")
    for instructor in instructors:
        print(f"   ID: {instructor.id}")
        print(f"   Nombre: {instructor.name}")
        print(f"   Especializacion: {instructor.specialization}")
        print(f"   Años de experiencia: {instructor.years_experience}")
        print(f"   Clases que imparte: {instructor.classes.count()}")
        print("   " + "-"*50)
else:
    print("\nNo hay instructores en la base de datos")
    print("\nOpciones para crear un instructor:\n")
    print("1. Usar el admin de Django:")
    print("   - Ve a: http://127.0.0.1:8000/admin/")
    print("   - Ingresa como superusuario")
    print("   - Ve a 'Classes' > 'Instructores' > 'Agregar instructor'")
    print("\n2. Ejecutar el script de creacion:")
    print("   - python crear_datos_prueba.py")

# Verificar clases
print("\n" + "="*60)
classes = GymClass.objects.all()
print(f"Total de clases: {classes.count()}")

if classes.exists():
    print("\nClases disponibles:\n")
    for gym_class in classes:
        print(f"   ID: {gym_class.id}")
        print(f"   Nombre: {gym_class.name}")
        print(f"   Instructor: {gym_class.instructor.name}")
        print(f"   Horario: {gym_class.schedule}")
        print("   " + "-"*50)
else:
    print("\nNo hay clases en la base de datos")

print("\n" + "="*60 + "\n")

