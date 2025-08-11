from rest_framework import serializers
from apps.training.models.course_trainer_employee_model import (
    CourseTrainerEmployee,
)


class SerializerCourseTrainerEmployee(serializers.ModelSerializer):
    class Meta:
        model = CourseTrainerEmployee
        fields = "__all__"
        depth = 2  # indica que debe mostrar las realaciones
