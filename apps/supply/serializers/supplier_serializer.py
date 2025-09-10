from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.common.models.town_model import Town
from apps.common.models.city_model import City
from apps.common.models.state_model import State
from apps.common.models.country_model import Country
from apps.common.utils.formatting_util import Formatter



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
class SupplierSerializer(serializers.ModelSerializer):
    tax_condition = serializers.SerializerMethodField()
    document_type = serializers.SerializerMethodField()
    regime_code = serializers.SerializerMethodField()
    
    town = serializers.PrimaryKeyRelatedField(
        queryset=Town.objects.all(),
        allow_null=True,
        required=False
    )
    town_detail = TownNestedSerializer(source="town", read_only=True)

    class Meta:
        model = Supplier
        fields = "__all__"
        depth = 2

    def to_representation(self, instance):
        data = super().to_representation(instance)
        Formatter.capitalize_fields(data, ['name', 'street'], mode='capitalize')
        Formatter.capitalize_fields(data, ['name','contact_person','town_detail.name'], mode='title')

        Formatter.capitalize_fields(data, [
            'town_detail.name',          # Localidad
            'town_detail.city.name',     # Ciudad
            'town_detail.city.state.name' # Provincia
            ], mode='title')
        return data

        print(town_detail.name)

    def get_tax_condition(self, obj):
        return {
            "id": obj.tax_condition,
            "name": obj.get_tax_condition_display()
        }
    
    def get_document_type(self, obj):
        return {
            "id": obj.document_type,
            "name": obj.get_document_type_display()
        }
    
    def get_regime_code(self, obj):
        return {
            "id": obj.regime_code,
            "name": obj.get_regime_code_display()
        }