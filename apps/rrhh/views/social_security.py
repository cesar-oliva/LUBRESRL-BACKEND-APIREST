from rest_framework import viewsets
from rrhh.models.social_security import SocialSecurity
from rrhh.serializers.social_security import SerializerSocialSecurity

# Create your views here.
class SocialSecurityViewSet(viewsets.ModelViewSet):
    queryset =SocialSecurity.objects.all()
    serializer_class = SerializerSocialSecurity
