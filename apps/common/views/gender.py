from rest_framework import viewsets
from common.models.gender import Gender
from common.serializers.gender import SerializerGender

# Create your views here.
class GenderViewSet(viewsets.ModelViewSet):
    queryset = Gender.objects.all()
    serializer_class = SerializerGender
