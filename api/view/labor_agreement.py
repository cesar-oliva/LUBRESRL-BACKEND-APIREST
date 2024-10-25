from rest_framework import viewsets
from api.models.labor_agreement import LaborAgreement
from api.serializer.labor_agreement import SerializerLaborAgreement

# Create your views here.
class LaborAgreementViewSet(viewsets.ModelViewSet):
    queryset =LaborAgreement.objects.all()
    serializer_class = SerializerLaborAgreement