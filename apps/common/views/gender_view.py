from rest_framework import viewsets
from apps.common.models.gender_model import Gender
from apps.common.serializers.gender_serializer import SerializerGender


# Create your views here.
class GenderViewSet(viewsets.ModelViewSet):
    queryset = Gender.objects.all()
    serializer_class = SerializerGender
