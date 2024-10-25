from rest_framework import viewsets
from api.models.departament import Departament
from api.serializer.departament import SerializerDepartament

# Create your views here.
class DepartamentViewSet(viewsets.ModelViewSet):
    queryset = Departament.objects.all()
    serializer_class = SerializerDepartament
