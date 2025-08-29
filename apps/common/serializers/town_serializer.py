from rest_framework import serializers
from apps.common.models.town_model import Town

class TownSerializer(serializers.ModelSerializer):
    city = serializers.SerializerMethodField()
    state = serializers.SerializerMethodField()

    class Meta:
        model = Town
        fields = "__all__"
        depth = 2

    def get_city(self, obj):
        if obj.city:
            return {
                "id": obj.city.id,
                "name": obj.city.name,
            }
        return None

    def get_state(self, obj):
        # Verifica que obj.city exista y que city tenga el atributo state
        if obj.city and hasattr(obj.city, "state") and obj.city.state:
            return {
                "id": obj.city.state.id,
                "name": obj.city.state.name,
            }
        return None
    