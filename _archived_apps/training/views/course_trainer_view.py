from rest_framework import viewsets
from apps.training.models.course_trainer_model import CourseTrainer
from apps.training.serializers.course_trainer_serializer import (
    SerializerCourseTrainer,
)


# Create your views here.
class CourseTrainerViewSet(viewsets.ModelViewSet):
    queryset = CourseTrainer.objects.all()
    serializer_class = SerializerCourseTrainer
