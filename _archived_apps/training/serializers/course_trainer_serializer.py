from rest_framework import serializers
from apps.training.models.course_trainer_model import CourseTrainer


class SerializerCourseTrainer(serializers.ModelSerializer):
    class Meta:
        model = CourseTrainer
        fields = "__all__"
        depth = 2  # indica que debe mostrar las realaciones
