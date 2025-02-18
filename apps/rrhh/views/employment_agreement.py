from rest_framework import viewsets
from rrhh.models.employment_agreement import EmploymentAgreement
from rrhh.serializers.employment_agreement import SerializerEmploymentAgreement

# Create your views here.
class EmploymentAgreementViewSet(viewsets.ModelViewSet):
    queryset = EmploymentAgreement.objects.all()
    serializer_class = SerializerEmploymentAgreement