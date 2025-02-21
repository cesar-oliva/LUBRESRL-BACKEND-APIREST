from rest_framework import viewsets
from company.models.department import Department
from company.serializers.department import SerializerDepartment

# Create your views here.
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = SerializerDepartment
