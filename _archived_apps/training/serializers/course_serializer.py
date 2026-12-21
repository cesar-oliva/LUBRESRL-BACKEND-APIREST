from rest_framework import serializers
from apps.training.models.course_model import Course


class SerializerCourse(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"
        depth = 2  # indica que debe mostrar las realaciones
