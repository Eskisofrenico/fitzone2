from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.core.paginator import Paginator
from .models import GymClass, Instructor


class ClassListView(ListView):
    model = GymClass
    template_name = 'classes/class_list.html'
    context_object_name = 'classes'
    paginate_by = 10

    def get_queryset(self):
        # Usar select_related para optimizar la consulta y cargar el instructor
        queryset = GymClass.objects.select_related('instructor').all()
        
        # Filtro por instructor
        instructor = self.request.GET.get('instructor')
        if instructor:
            queryset = queryset.filter(instructor__name__icontains=instructor)
        
        # Filtro por duración
        duration = self.request.GET.get('duration')
        if duration:
            queryset = queryset.filter(duration=duration)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['instructors'] = Instructor.objects.all()
        return context


class ClassDetailView(DetailView):
    model = GymClass
    template_name = 'classes/class_detail.html'
    context_object_name = 'gym_class'


class InstructorListView(ListView):
    model = Instructor
    template_name = 'classes/instructor_list.html'
    context_object_name = 'instructors'
    paginate_by = 10


class InstructorDetailView(DetailView):
    model = Instructor
    template_name = 'classes/instructor_detail.html'
    context_object_name = 'instructor'

