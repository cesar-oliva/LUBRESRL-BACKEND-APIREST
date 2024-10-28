from rest_framework import viewsets
from api.models.models_social_security import SocialSecurity
from api.serializer.serializer_social_security import SerializerSocialSecurity

# Create your views here.
class SocialSecurityViewSet(viewsets.ModelViewSet):
    queryset =SocialSecurity.objects.all()
    serializer_class = SerializerSocialSecurity
