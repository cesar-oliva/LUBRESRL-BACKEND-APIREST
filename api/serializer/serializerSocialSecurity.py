from rest_framework import serializers
from api.models.socialSecurity import SocialSecurity

class SerializerSocialSecurity(serializers.ModelSerializer):
    class Meta:
        model = SocialSecurity
        fields = '__all__'