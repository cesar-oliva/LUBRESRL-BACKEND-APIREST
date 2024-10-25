from rest_framework import serializers
from api.models.social_security import SocialSecurity

class SerializerSocialSecurity(serializers.ModelSerializer):
    class Meta:
        model = SocialSecurity
        fields = '__all__'