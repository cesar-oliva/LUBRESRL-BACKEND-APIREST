from rest_framework import viewsets
from rrhh.models.models_gender import Gender
from rrhh.serializers.serializer_gender import SerializerGender

# Create your views here.
class GenderViewSet(viewsets.ModelViewSet):
    queryset = Gender.objects.all()
    serializer_class = SerializerGender
