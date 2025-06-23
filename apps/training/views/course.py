from rest_framework import viewsets
from apps.training.models.course import Course
from apps.training.serializers.course import SerializerCourse

# Create your views here.
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = SerializerCourse
