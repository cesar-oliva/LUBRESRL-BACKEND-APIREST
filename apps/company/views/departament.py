from rest_framework import viewsets
from company.models.departament import Departament
from company.serializers.departament import SerializerDepartament

# Create your views here.
class DepartamentViewSet(viewsets.ModelViewSet):
    queryset = Departament.objects.all()
    serializer_class = SerializerDepartament
