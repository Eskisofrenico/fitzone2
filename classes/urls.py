from django.urls import path
from .views import ClassListView, ClassDetailView, InstructorListView, InstructorDetailView

app_name = 'classes'

urlpatterns = [
    path('', ClassListView.as_view(), name='class_list'),
    path('<int:pk>/', ClassDetailView.as_view(), name='class_detail'),
    path('instructors/', InstructorListView.as_view(), name='instructor_list'),
    path('instructors/<int:pk>/', InstructorDetailView.as_view(), name='instructor_detail'),
]

