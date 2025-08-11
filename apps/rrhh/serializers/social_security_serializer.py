from rest_framework import serializers
from apps.rrhh.models.social_security_model import SocialSecurity


class SerializerSocialSecurity(serializers.ModelSerializer):
    class Meta:
        model = SocialSecurity
        fields = "__all__"
