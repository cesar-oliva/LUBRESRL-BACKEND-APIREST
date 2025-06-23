from rest_framework import viewsets
from apps.training.models.courseTrainerEmployee import CourseTrainerEmployee  
from apps.training.serializers.courseTrainerEmployee import SerializerCourseTrainerEmployee

# Create your views here.
class CourseTrainerEmployeeViewSet(viewsets.ModelViewSet):
    queryset = CourseTrainerEmployee.objects.all()
    serializer_class = SerializerCourseTrainerEmployee
