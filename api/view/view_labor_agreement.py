from rest_framework import viewsets
from api.models.models_labor_agreement import LaborAgreement
from api.serializer.serializer_labor_agreement import SerializerLaborAgreement

# Create your views here.
class LaborAgreementViewSet(viewsets.ModelViewSet):
    queryset =LaborAgreement.objects.all()
    serializer_class = SerializerLaborAgreement