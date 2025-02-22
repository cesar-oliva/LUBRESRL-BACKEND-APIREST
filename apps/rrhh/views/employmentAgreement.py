from rest_framework import viewsets
from rrhh.models.employmentAgreement import EmploymentAgreement
from rrhh.serializers.employmentAgreement import SerializerEmploymentAgreement

# Create your views here.
class EmploymentAgreementViewSet(viewsets.ModelViewSet):
    queryset = EmploymentAgreement.objects.all()
    serializer_class = SerializerEmploymentAgreement