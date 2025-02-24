from rest_framework import serializers
from training.models.course import Course

class SerializerCourse(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'
        depth = 2 # indica que debe mostrar las realaciones