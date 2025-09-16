from rest_framework import serializers
from datetime import date, datetime
import requests
from django.db import transaction
import calendar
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
from apps.supply.models.withholding_model import Withholding
from apps.supply.models.gross_tax_model import GrossTax
from apps.supply.models.income_tax_model import IncomeTax
from apps.supply.models.supplier_withholding_model import SupplierWithholding


API_URL = "http://tenant.local:9000/api/supply/supplier-files/search-by-cuil/"

def get_default_dates():
    today = date.today()
    first_day = today.replace(day=1)
    last_day = today.replace(day=calendar.monthrange(today.year, today.month)[1])
    return first_day, last_day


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

    # regimens_detail = SupplierRegimenSerializer(
    #     source='supplierregimen_set',
    #     many=True,
    #     read_only=True
    # )
    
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
    
    def get_grosstax_data(cuit):
        try:
            response = requests.get(f"{API_URL}{cuit}/", timeout=5)
            response.raise_for_status()
            data = response.json()
            return {
                "start_date": datetime.strptime(data.get("DESDE"), "%Y%m%d").date(),
                "valid_until": datetime.strptime(data.get("HASTA"), "%Y%m%d").date(),
                "denomination": data.get("DENOMINACION", "LUBRE S R L"),
                "percentage": float(data.get("PORCENTAJE", 7)),
            }
        except (requests.RequestException, ValueError, KeyError):
            first_day, last_day = get_default_dates()
            return {
                "start_date": first_day,
                "valid_until": last_day,
                "denomination": "LUBRE S R L",
                "percentage": 7.0,
            }

    
    def create(self, validated_data):
        regimens_data = validated_data.pop('regimens', [])
        with transaction.atomic():
            supplier = Supplier.objects.create(**validated_data)

            # Crear regímenes asociados
            for code in regimens_data:
                try:
                    regimen = IncomeTaxRegimen.objects.get(pk=code)
                    SupplierRegimen.objects.create(supplier=supplier, income_tax_regimen=regimen)
                except IncomeTaxRegimen.DoesNotExist:
                    continue

            # Obtener datos de GrossTax
            grosstax_data = self.get_grosstax_data(supplier.document_number)
            print(grosstax_data)

            # # Crear SupplierWithholding automáticamente
            # for wh in Withholding.objects.all():
            #     tax_id = None
            #     if wh.tax_code == 217 and supplier.tax_condition in [1, 2]:
            #         tax = IncomeTax.objects.filter(
            #             code_regimen=supplier.code_regimen,
            #             tax_condition=supplier.tax_condition
            #         ).first()
            #         if tax:
            #             tax_id = tax.id
            #     else:
            #         tax, _ = GrossTax.objects.get_or_create(
            #             cuit=supplier.document_number,
            #             defaults={
            #                 "name": grosstax_data["denomination"],
            #                 "tax_rate": grosstax_data["percentage"],
            #                 "start_date": grosstax_data["start_date"],
            #                 "valid_until": grosstax_data["valid_until"],
            #             }
            #         )
            #         tax_id = tax.id

            #     if tax_id:
            #         SupplierWithholding.objects.create(
            #             supplier=supplier,
            #             withholding=wh,
            #             tax_id=tax_id
            #         )

        return supplier

    def create_default_withholdings(self, supplier):
        # Obtener todas las retenciones
        withholdings = Withholding.objects.all()
        
        for wh in withholdings:
            tax_id = None
            if wh.tax_code == 217 and supplier.tax_condition in [1, 2]:
                # Buscar en IncomeTax según code_regimen y tax_condition
                tax = IncomeTax.objects.filter(
                    code_regimen=supplier.code_regimen,
                    tax_condition=supplier.tax_condition
                ).first()
                if tax:
                    tax_id = tax.id
            else:
                # Para otras retenciones, buscar en GrossTax según CUIT
                tax = GrossTax.objects.filter(cuit=supplier.document_number).first()
                if tax:
                    tax_id = tax.id
            
            # Crear SupplierWithholding solo si encontramos tax
            if tax_id:
                SupplierWithholding.objects.create(
                    supplier=supplier,
                    withholding=wh,
                    tax_id=tax_id
                )


    def get_regimens_detail(self, obj):
        return [
            {
                "code_regimen": sr.income_tax_regimen.code_regimen,
                "description": sr.income_tax_regimen.description
            }
            for sr in obj.supplierregimen_set.select_related('income_tax_regimen').all()
        ]