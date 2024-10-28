from rest_framework import viewsets
from api.models.models_departament import Departament
from api.serializer.serializer_departament import SerializerDepartament

# Create your views here.
class DepartamentViewSet(viewsets.ModelViewSet):
    queryset = Departament.objects.all()
    serializer_class = SerializerDepartament
