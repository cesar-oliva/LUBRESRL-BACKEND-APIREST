from rest_framework import viewsets
from apps.common.models.gender import Gender
from apps.common.serializers.gender import SerializerGender

# Create your views here.
class GenderViewSet(viewsets.ModelViewSet):
    queryset = Gender.objects.all()
    serializer_class = SerializerGender
