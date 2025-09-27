from apps.common.models.city_model import City
from apps.common.models.state_model import State
from apps.common.models.country_model import Country
from apps.common.models.town_model import Town
from apps.common.models.address_model import Address
from rest_framework import serializers

# ------------------------------
# SERIALIZERS ANIDADOS
# ------------------------------
class CountryNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ["id", "name"]

class StateNestedSerializer(serializers.ModelSerializer):
    country = CountryNestedSerializer(read_only=True)
    class Meta:
        model = State
        fields = ["id", "name", "country"]

class CityNestedSerializer(serializers.ModelSerializer):
    state = StateNestedSerializer(read_only=True)
    class Meta:
        model = City
        fields = ["id", "name", "state"]

class TownNestedSerializer(serializers.ModelSerializer):
    city = CityNestedSerializer(read_only=True)
    class Meta:
        model = Town
        fields = ["id", "code", "name", "city"]


class AddressSerializer(serializers.ModelSerializer):
    town_detail = TownNestedSerializer(read_only=True, source='town')

    class Meta:
        model = Address  # o el modelo real de Address
        fields = [
            "street",
            "number",
            "floor",
            "apartment",
            "block",
            "lot",
            "house",
            "neighborhood",
            "additional_reference",
            "town",
            "town_detail",  # <-- ahora incluye detalle
        ]