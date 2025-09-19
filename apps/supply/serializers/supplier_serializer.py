from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.common.models.country_model import Country
from apps.common.models.state_model import State
from apps.common.models.city_model import City
from apps.common.models.town_model import Town
from apps.common.utils.formatting_util import Formatter
from apps.supply.serializers.supplier_withholding_serializer import SupplierWithholdingSerializer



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
    regimens_detail = serializers.SerializerMethodField()
    withholdings = serializers.SerializerMethodField()
    town_detail = TownNestedSerializer(source="town", read_only=True)

    class Meta:
        model = Supplier
        fields = [
            "document_number",
            "name",
            "tax_condition",
            "document_type",
            "regimens_detail",
            "street",
            "number",
            "town_detail",
            "withholdings",
            "is_active",
        ]

    def to_representation(self, instance):
        data = super().to_representation(instance)
        Formatter.capitalize_fields(data, ["name"], mode="title")
        Formatter.capitalize_fields(data, ["town_detail.name"], mode="title")
        return data

    def get_tax_condition(self, obj):
        return {"id": obj.tax_condition, "name": obj.get_tax_condition_display()}

    def get_document_type(self, obj):
        return {"id": obj.document_type, "name": obj.get_document_type_display()}

    def get_regimens_detail(self, obj):
        return [
            {
                "code_regimen": sr.income_tax_regimen.code_regimen,
                "description": sr.income_tax_regimen.description,
            }
            for sr in obj.supplierregimen_set.select_related("income_tax_regimen").all()
        ]

    def get_withholdings(self, obj):
        qs = obj.supplierwithholding_set.select_related("tax").all()
        result = []
        for w in qs:
            result.append({
                "withholding": w.withholding.tax_code, 
                "withholding_name": w.withholding.name, 
                "tax_detail": {
                    "id": w.tax.id,
                    "default_tax_rate": str(w.tax.default_tax_rate),
                    "start_date": w.tax.start_date,
                    "valid_until": w.tax.valid_until,
                    "is_active": w.tax.is_active,
                    "supplier": str(obj.document_number),
                }
            })
        return result