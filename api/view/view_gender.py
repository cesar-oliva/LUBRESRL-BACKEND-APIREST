from rest_framework import viewsets
from api.models.models_gender import Gender
from api.serializer.serializer_gender import SerializerGender

# Create your views here.
class GenderViewSet(viewsets.ModelViewSet):
    queryset = Gender.objects.all()
    serializer_class = SerializerGender
