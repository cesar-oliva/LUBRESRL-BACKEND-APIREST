from rest_framework import viewsets
from api.models.models_employee import Employee
from api.serializer.serializer_employee import SerializerEmployee
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class EmployeeViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Employee.objects.all()
    serializer_class = SerializerEmployee
