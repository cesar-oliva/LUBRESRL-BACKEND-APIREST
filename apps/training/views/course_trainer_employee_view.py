from rest_framework import viewsets
from apps.training.models.course_trainer_employee_model import (
    CourseTrainerEmployee,
)
from apps.training.serializers.course_trainer_employee_serializer import (
    SerializerCourseTrainerEmployee,
)


# Create your views here.
class CourseTrainerEmployeeViewSet(viewsets.ModelViewSet):
    queryset = CourseTrainerEmployee.objects.all()
    serializer_class = SerializerCourseTrainerEmployee
