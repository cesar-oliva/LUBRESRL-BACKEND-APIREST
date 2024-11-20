from rest_framework import viewsets
from rrhh.models.models_social_security import SocialSecurity
from rrhh.serializers.serializer_social_security import SerializerSocialSecurity

# Create your views here.
class SocialSecurityViewSet(viewsets.ModelViewSet):
    queryset =SocialSecurity.objects.all()
    serializer_class = SerializerSocialSecurity
