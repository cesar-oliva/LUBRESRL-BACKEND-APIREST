from rest_framework import viewsets
from common.models.models_gender import Gender
from common.serializers.serializer_gender import SerializerGender

# Create your views here.
class GenderViewSet(viewsets.ModelViewSet):
    queryset = Gender.objects.all()
    serializer_class = SerializerGender
