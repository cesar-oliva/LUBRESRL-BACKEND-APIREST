from rest_framework import viewsets
from api.models.laborAgreement import LaborAgreement
from api.serializer.serializerLaborAgreement import SerializerLaborAgreement

# Create your views here.
class LaborAgreementViewSet(viewsets.ModelViewSet):
    queryset =LaborAgreement.objects.all()
    serializer_class = SerializerLaborAgreement