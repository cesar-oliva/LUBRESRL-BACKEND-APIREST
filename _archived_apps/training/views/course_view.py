from rest_framework import viewsets
from apps.training.models.course_model import Course
from apps.training.serializers.course_serializer import SerializerCourse


# Create your views here.
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = SerializerCourse
