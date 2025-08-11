from rest_framework import viewsets
from apps.enterprise.models.department_model import Department
from apps.enterprise.serializers.department_serializer import (
    DepartmentSerializer,
)


# Create your views here.
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
