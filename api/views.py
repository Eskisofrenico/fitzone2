from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from classes.models import GymClass, Instructor
import json

@method_decorator(csrf_exempt, name='dispatch')
class ClassApiView(View):
    def get(self, request):
        classes = GymClass.objects.all()
        data = []
        for c in classes:
            data.append({
                'id': c.id,
                'name': c.name,
                'description': c.description,
                'instructor': c.instructor.name,
                'schedule': c.schedule,
                'capacity': c.capacity,
                'duration': c.duration,
            })
        return JsonResponse(data, safe=False)

    def post(self, request):
        try:
            data = json.loads(request.body)
            
            # Simple validation
            if not all(k in data for k in ['name', 'description', 'instructor_id', 'schedule']):
                return JsonResponse({'error': 'Missing fields'}, status=400)
                
            instructor = Instructor.objects.get(pk=data['instructor_id'])
            
            gym_class = GymClass.objects.create(
                name=data['name'],
                description=data['description'],
                instructor=instructor,
                schedule=data['schedule'],
                capacity=data.get('capacity', 20),
                duration=data.get('duration', 60),
                img=data.get('img', 'https://via.placeholder.com/150')
            )
            
            return JsonResponse({
                'id': gym_class.id,
                'message': 'Class created successfully'
            }, status=201)
            
        except Instructor.DoesNotExist:
            return JsonResponse({'error': 'Instructor not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
