from rest_framework import viewsets
from apps.rrhh.serializers.social_security_serializer import (
    SerializerSocialSecurity,
)
from apps.rrhh.services.social_security_service import SocialSecurityService


class SocialSecurityViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerSocialSecurity

    def get_queryset(self):
        return SocialSecurityService.get_all_social_security()
