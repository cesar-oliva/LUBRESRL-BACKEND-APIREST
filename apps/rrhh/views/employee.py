from rest_framework import viewsets
from rrhh.models.employee import Employee
from rrhh.serializers.employee import SerializerEmployee
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class EmployeeViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Employee.objects.all()
    serializer_class = SerializerEmployee
