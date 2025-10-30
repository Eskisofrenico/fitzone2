from django.contrib import admin
from .models import Instructor, GymClass, Membership


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization', 'years_experience', 'created']
    list_filter = ['specialization', 'years_experience']
    search_fields = ['name', 'specialization', 'bio']
    ordering = ['name']


@admin.register(GymClass)
class GymClassAdmin(admin.ModelAdmin):
    # Personalización avanzada con 5+ parámetros
    list_display = ['name', 'instructor', 'schedule', 'duration', 'capacity', 'created']
    list_filter = ['instructor', 'duration', 'capacity', 'created']
    search_fields = ['name', 'description', 'schedule', 'instructor__name']
    ordering = ['name']
    list_per_page = 20
    readonly_fields = ['created', 'updated']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('name', 'description', 'img')
        }),
        ('Detalles de la Clase', {
            'fields': ('instructor', 'schedule', 'duration', 'capacity')
        }),
        ('Auditoría', {
            'fields': ('created', 'updated')
        }),
    )


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'duration_months', 'classes_per_week', 'includes_nutrition']
    list_filter = ['duration_months', 'includes_nutrition', 'classes_per_week']
    search_fields = ['name', 'description']
    ordering = ['price']

