from rest_framework import serializers
from apps.training.models.courseTrainerEmployee import CourseTrainerEmployee

class SerializerCourseTrainerEmployee(serializers.ModelSerializer):
    class Meta:
        model = CourseTrainerEmployee
        fields = '__all__'
        depth = 2 # indica que debe mostrar las realaciones