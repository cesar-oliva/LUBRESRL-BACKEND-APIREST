from rest_framework import viewsets
from api.models.employee import Employee
from api.serializer.serializerEmployee import SerializerEmployee

# Create your views here.
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = SerializerEmployee
