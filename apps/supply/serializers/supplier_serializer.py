from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.common.models.town_model import Town
from apps.common.utils.formatting_util import Formatter


class SupplierSerializer(serializers.ModelSerializer):
    tax_condition = serializers.SerializerMethodField()
    #town = serializers.PrimaryKeyRelatedField(queryset=Town.objects.all(), allow_null=True, required=False)
    # town_detail = TownNestedSerializer(source="town", read_only=True)

    class Meta:
        model = Supplier
        fields = "__all__"
        depth = 3

    def create(self, validated_data):
        # town viene en validated_data como un objeto Town
        print(validated_data)
        town = validated_data.pop('town', None)
        supplier = Supplier.objects.create(**validated_data)
        if town:
            supplier.town = town
            supplier.save()
        return supplier

    def to_representation(self, instance):
        data = super().to_representation(instance)
        Formatter.capitalize_fields(data, ['name', 'street'], mode='capitalize')
        Formatter.capitalize_fields(data, ['name','contact_person','town_detail.name'], mode='title')
        return data

    def get_tax_condition(self, obj):
        return {
            "id": obj.tax_condition,
            "name": obj.get_tax_condition_display()
        }