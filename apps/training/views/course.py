from rest_framework import viewsets
from training.models.course import Course
from training.serializers.course import SerializerCourse

# Create your views here.
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = SerializerCourse
