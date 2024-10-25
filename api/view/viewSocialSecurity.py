from rest_framework import viewsets
from api.models.socialSecurity import SocialSecurity
from api.serializer.serializerSocialSecurity import SerializerSocialSecurity

# Create your views here.
class SocialSecurityViewSet(viewsets.ModelViewSet):
    queryset =SocialSecurity.objects.all()
    serializer_class = SerializerSocialSecurity
