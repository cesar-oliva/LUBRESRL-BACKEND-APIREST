from rest_framework import serializers
from apps.common.models.town_model import Town

class TownSerializer(serializers.ModelSerializer):

    class Meta:
        model = Town
        fields = "__all__"
        depth = 2
