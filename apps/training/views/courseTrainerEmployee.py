from rest_framework import viewsets
from training.models.courseTrainerEmployee import CourseTrainerEmployee  
from training.serializers.courseTrainerEmployee import SerializerCourseTrainerEmployee

# Create your views here.
class CourseTrainerEmployeeViewSet(viewsets.ModelViewSet):
    queryset = CourseTrainerEmployee.objects.all()
    serializer_class = SerializerCourseTrainerEmployee
