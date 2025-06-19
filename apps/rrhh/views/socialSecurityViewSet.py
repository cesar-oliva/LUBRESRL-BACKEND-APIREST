from rest_framework import viewsets
from rrhh.serializers.socialSecurity import SerializerSocialSecurity
from rrhh.services.socialSecurityService import SocialSecurityService

class SocialSecurityViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerSocialSecurity

    def get_queryset(self):
        return SocialSecurityService.get_all_social_security()