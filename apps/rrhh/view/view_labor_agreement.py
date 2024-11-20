from rest_framework import viewsets
from rrhh.models.models_labor_agreement import LaborAgreement
from rrhh.serializers.serializer_labor_agreement import SerializerLaborAgreement

# Create your views here.
class LaborAgreementViewSet(viewsets.ModelViewSet):
    queryset =LaborAgreement.objects.all()
    serializer_class = SerializerLaborAgreement