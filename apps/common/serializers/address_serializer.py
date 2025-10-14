from rest_framework import serializers
from apps.common.models.address_model import Address
from apps.common.enums.street_type_choice_enum import StreetTypeChoice
from apps.common.services.address_service import AddressService
from apps.common.utils.formatting_text_util import FormatterText

class AddressSerializer(serializers.ModelSerializer):    
    service = AddressService()
    class Meta:
        model = Address
        fields = [
            "id",
            "town",
            "street_type",
            "street",
            "number",
            "floor",
            "apartment",
            "neighborhood",
            "block",
            "lot",
            "house",
            "additional_reference",
            "raw_address",  
        ]
        
    # ------------------------------
    # REPRESENTACIÓN
    # ------------------------------
    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['street_type'] = {
            "id": StreetTypeChoice(instance.street_type).value,
            "name": StreetTypeChoice(instance.street_type).label,
        }
        data['town'] = { 
            "city": {
                "id": instance.town.city.id,
                "name": FormatterText.title_case(instance.town.city.name),
                "state":{
                    "id": instance.town.city.state.id,
                    "name": FormatterText.title_case(instance.town.city.state.name),
                    "country":{
                        "id": instance.town.city.state.country.id,
                        "name": FormatterText.title_case(instance.town.city.state.country.name),
                    }
                },
            },                           
            "id": instance.town.id,                                     
            "name": FormatterText.title_case(instance.town.name),
            "code": instance.town.code
        }
        if instance.floor is None: data.pop('floor', None)
        if instance.apartment is None: data.pop('apartment', None)
        if instance.neighborhood is None: data.pop('neighborhood', None)
        if instance.block is None: data.pop('block', None)
        if instance.lot is None: data.pop('lot', None)
        if instance.house is None: data.pop('house', None)
        if instance.additional_reference is None: data.pop('additional_reference', None)
        FormatterText.capitalize_fields(data, ["street"], mode="title")
        FormatterText.capitalize_fields(data, ["street_type"], mode="title")
        FormatterText.capitalize_fields(data, ["apartment"], mode="title")
        FormatterText.capitalize_fields(data, ["neighborhood"], mode="title")
        FormatterText.capitalize_fields(data, ["additional_reference"], mode="title")
        FormatterText.capitalize_fields(data, ["raw_address"], mode="title")
        return data
        
    # ------------------------------
    # CREATE / UPDATE delegados al service
    # ------------------------------
    def create(self, validated_data):
        return self.service.create_address(validated_data)


