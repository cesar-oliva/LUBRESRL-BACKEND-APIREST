from rest_framework import viewsets
from apps.enterprise.models.department import Department
from apps.enterprise.serializers.department import SerializerDepartment

# Create your views here.
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = SerializerDepartment
