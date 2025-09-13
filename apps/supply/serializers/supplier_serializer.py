from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.common.models.town_model import Town
from apps.common.models.city_model import City
from apps.common.models.state_model import State
from apps.common.models.country_model import Country
from apps.common.utils.formatting_util import Formatter
from apps.supply.serializers.supplier_withholding_serializer import SupplierWithholdingSerializer
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.supply.models.supplier_regimen_model import SupplierRegimen
from apps.supply.serializers.supplier_regimen_serializer import SupplierRegimenSerializer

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
    withholdings = SupplierWithholdingSerializer(
        source='supplierwithholding_set', many=True, read_only=True
    )
    regimens = serializers.ListField(
        child=serializers.CharField(), 
        write_only=True
    )

    regimens_detail = SupplierRegimenSerializer(
        source='supplierregimen_set',
        many=True,
        read_only=True
    )
    
    regimens_detail = serializers.SerializerMethodField(read_only=True)
    
    town = serializers.PrimaryKeyRelatedField(
        queryset=Town.objects.all(),
        allow_null=True,
        required=False
    )
    town_detail = TownNestedSerializer(source="town", read_only=True)

    class Meta:
        model = Supplier
        fields = "__all__"
        extra_fields = ["regimens_detail"]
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
    
    def create(self, validated_data):
        regimens_data = validated_data.pop('regimens', [])
        supplier = Supplier.objects.create(**validated_data)

        for code in regimens_data:
            regimen = IncomeTaxRegimen.objects.get(pk=code)
            SupplierRegimen.objects.create(supplier=supplier, income_tax_regimen=regimen)

        return supplier

    def get_regimens_detail(self, obj):
        return [
            {
                "code_regimen": sr.income_tax_regimen.code_regimen,
                "description": sr.income_tax_regimen.description
            }
            for sr in obj.supplierregimen_set.select_related('income_tax_regimen').all()
        ]