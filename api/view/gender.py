from rest_framework import viewsets
from api.models.gender import Gender
from api.serializer.gender import SerializerGender

# Create your views here.
class GenderViewSet(viewsets.ModelViewSet):
    queryset = Gender.objects.all()
    serializer_class = SerializerGender
