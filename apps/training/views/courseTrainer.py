from rest_framework import viewsets
from apps.training.models.courseTrainer import CourseTrainer  
from apps.training.serializers.courseTrainer import SerializerCourseTrainer

# Create your views here.
class CourseTrainerViewSet(viewsets.ModelViewSet):
    queryset = CourseTrainer.objects.all()
    serializer_class = SerializerCourseTrainer
