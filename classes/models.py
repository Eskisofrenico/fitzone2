from django.db import models
from django.urls import reverse


class Instructor(models.Model):
    """Modelo para los instructores del gimnasio"""
    name = models.CharField(max_length=100, verbose_name="Nombre")
    specialization = models.CharField(max_length=150, verbose_name="Especialización")
    bio = models.TextField(verbose_name="Biografía")
    img = models.URLField(max_length=500, verbose_name="URL de Imagen")
    years_experience = models.IntegerField(default=0, verbose_name="Años de Experiencia")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")

    class Meta:
        verbose_name = "Instructor"
        verbose_name_plural = "Instructores"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('instructor_detail', kwargs={'pk': self.pk})


class GymClass(models.Model):
    """Modelo para las clases del gimnasio"""
    name = models.CharField(max_length=100, verbose_name="Nombre")
    description = models.TextField(verbose_name="Descripción")
    img = models.URLField(max_length=500, verbose_name="URL de Imagen")
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name='classes', verbose_name="Instructor")
    schedule = models.CharField(max_length=200, verbose_name="Horario")
    capacity = models.IntegerField(default=20, verbose_name="Capacidad")
    duration = models.IntegerField(default=60, verbose_name="Duración (minutos)")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")

    class Meta:
        verbose_name = "Clase"
        verbose_name_plural = "Clases"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('class_detail', kwargs={'pk': self.pk})


class Membership(models.Model):
    """Modelo para los tipos de membresía"""
    name = models.CharField(max_length=100, verbose_name="Nombre")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    description = models.TextField(verbose_name="Descripción")
    duration_months = models.IntegerField(default=1, verbose_name="Duración (meses)")
    classes_per_week = models.IntegerField(default=3, verbose_name="Clases por Semana")
    includes_nutrition = models.BooleanField(default=False, verbose_name="Incluye Nutrición")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")

    class Meta:
        verbose_name = "Membresía"
        verbose_name_plural = "Membresías"
        ordering = ['price']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('membership_list')

