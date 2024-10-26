from rest_framework import viewsets
from api.models.employee import Employee
from api.serializer.employee import SerializerEmployee
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class EmployeeViewSet(viewsets.ModelViewSet):
    #permission_classes = [IsAuthenticated]
    queryset = Employee.objects.all()
    serializer_class = SerializerEmployee
