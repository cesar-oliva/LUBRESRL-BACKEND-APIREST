from rest_framework import viewsets
from .serializer import CompanySerializer
from .models import Company

# Create your views here.
class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
