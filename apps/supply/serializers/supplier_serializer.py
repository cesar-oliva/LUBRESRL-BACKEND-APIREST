from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.common.utils.formatting_util import Formatter

class SupplierSerializer(serializers.ModelSerializer):
       
    class Meta:
        model = Supplier
        fields = "__all__"
        depth = 1

    def to_representation(self, instance):
        data = super().to_representation(instance)
        Formatter.capitalize_fields(data, ['name', 'street'], mode='capitalize')
        Formatter.capitalize_fields(data, ['name','contact_person','supplier__town.name'], mode='title')
        
        from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.common.utils.formatting_util import Formatter

class SupplierSerializer(serializers.ModelSerializer):
       
    class Meta:
        model = Supplier
        fields = "__all__"
        depth = 1

    def to_representation(self, instance):
        data = super().to_representation(instance)
        Formatter.capitalize_fields(data, ['name', 'street'], mode='capitalize')
        Formatter.capitalize_fields(data, ['name','contact_person','supplier__town.name'], mode='title')
        
        # Capitalizar campo anidado: town.name
        if 'town' in data and isinstance(data['town'], dict):
            data['town']['name'] = Formatter.title_case(data['town'].get('name'))

        return data

 