from rest_framework import viewsets
from rrhh.models.socialSecurity import SocialSecurity
from rrhh.serializers.socialSecurity import SerializerSocialSecurity

# Create your views here.
class SocialSecurityViewSet(viewsets.ModelViewSet):
    queryset =SocialSecurity.objects.all()
    serializer_class = SerializerSocialSecurity
