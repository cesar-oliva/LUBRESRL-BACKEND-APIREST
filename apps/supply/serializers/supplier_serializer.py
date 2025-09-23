import json
from django.conf import settings
import os
from rest_framework import serializers
from django.db import transaction
import requests
from apps.supply.models.supplier_model import Supplier
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.models.withholding_model import Withholding
from apps.supply.models.income_tax_model import IncomeTax
from apps.common.models.town_model import Town
from apps.common.utils.formatting_util import Formatter
from apps.supply.serializers.supplier_withholding_serializer import SupplierWithholdingSerializer
from apps.common.models.city_model import City
from apps.common.models.state_model import State
from apps.common.models.country_model import Country
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.supply.services.process_uploaded_supplier_service import process_uploaded_supplier_file_to_json
import os
import datetime
import calendar
from decimal import Decimal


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


# ------------------------------
# SUPPLIER SERIALIZER
# ------------------------------
class SupplierSerializer(serializers.ModelSerializer):
    # Lectura
    tax_condition = serializers.SerializerMethodField(read_only=True)
    document_type = serializers.SerializerMethodField(read_only=True)
    regimens_detail = serializers.SerializerMethodField(read_only=True)
    withholdings_detail = serializers.SerializerMethodField(read_only=True)
    town_detail = TownNestedSerializer(read_only=True, source="town")

    # Escritura
    town = serializers.PrimaryKeyRelatedField(
        queryset=Town.objects.all(), write_only=True, required=False
    )
    regimens = serializers.ListField(
        child=serializers.CharField(), write_only=True, required=False
    )
    withholdings = SupplierWithholdingSerializer(
        many=True, write_only=True, required=False
    )

    class Meta:
        model = Supplier
        fields = [
            "document_number",
            "name",
            "tax_condition",
            "document_type",
            "street",
            "number",
            "town",           # write
            "town_detail",    # read
            "regimens",       # write
            "regimens_detail",# read
            "withholdings",       # write
            "withholdings_detail",# read
            "is_active",
        ]

    # ------------------------------
    # CREATE
    # ------------------------------
    def create(self, validated_data):
        regimens_data = validated_data.pop("regimens", [])
        withholdings_data = validated_data.pop("withholdings", [])

        with transaction.atomic():
            supplier = super().create(validated_data)

            # Regimens
            for regimen_code in regimens_data:
                supplier.supplierregimen_set.create(
                    income_tax_regimen_id=regimen_code
                )

            # Withholding 217 (Ganancias)
            ganancias_wh = Withholding.objects.get(pk=217)
            for regimen_code in regimens_data:
                tax_entry = IncomeTax.objects.filter(
                    code_regimen=regimen_code,
                    tax_condition=supplier.tax_condition
                ).first()
                if tax_entry:
                    SupplierWithholding.objects.update_or_create(
                        supplier=supplier,
                        withholding=ganancias_wh,
                        income_tax_regimen=regimen_code,
                        defaults={
                            "default_tax_rate": tax_entry.default_tax_rate,
                            "start_date": tax_entry.start_date,
                            "valid_until": tax_entry.valid_until
                        }
                    )

            # --- Withholding 924 (Ingresos Brutos) ---
        # --- Withholding 924 (Ingresos Brutos) ---
        gross_wh = Withholding.objects.get(pk=924)
        regimen = IncomeTaxRegimen.objects.get(pk=00)  # o None si no aplica

        # Obtener la carpeta más reciente
        json_folder = os.path.join(settings.MEDIA_ROOT, "documents/supply/withholding")
        folders = sorted([f for f in os.listdir(json_folder) if os.path.isdir(os.path.join(json_folder, f))])
        data = []
        if folders:
            latest_folder = folders[-1]
            json_file_path = os.path.join(json_folder, latest_folder, f"{latest_folder}.json")
            if os.path.exists(json_file_path):
                with open(json_file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)  # ⚠ aquí no usar .get()

        # Buscar el CUIT del supplier
        match = next((r for r in data if r.get("CUIT") == str(supplier.document_number)), None)
        if match:
            rate = Decimal(match.get("PORCENTAJE", "0").replace(",", "."))
            start_date = datetime.date.today().replace(day=1)
            last_day = calendar.monthrange(datetime.date.today().year, datetime.date.today().month)[1]
            valid_until = datetime.date.today().replace(day=last_day)

            SupplierWithholding.objects.update_or_create(
                supplier=supplier,
                withholding=gross_wh,
                income_tax_regimen=regimen,
                defaults={
                    "default_tax_rate": rate,
                    "start_date": start_date,
                    "valid_until": valid_until,
                }
            )

        return supplier

    # ------------------------------
    # UPDATE
    # ------------------------------
    def update(self, instance, validated_data):
        regimens_data = validated_data.pop("regimens", None)
        withholdings_data = validated_data.pop("withholdings", [])
        ganancias_wh = Withholding.objects.get(pk=217)

        with transaction.atomic():
            instance = super().update(instance, validated_data)

            # Regimens
            
            if regimens_data is not None:
                instance.supplierregimen_set.all().delete()
                for regimen_code in regimens_data:
                    instance.supplierregimen_set.create(
                        income_tax_regimen_id=regimen_code
                    )
            print("instance",instance)
            print("regimens_data",regimens_data)
            for regimen_code in regimens_data:
                regimen = IncomeTaxRegimen.objects.get(pk=regimen_code)
                tax_entry = IncomeTax.objects.filter(
                    code_regimen=regimen_code,
                    tax_condition=instance.tax_condition
                ).first()
                print("tax_entry",tax_entry)
                if tax_entry:
                    SupplierWithholding.objects.update_or_create(
                        supplier=instance,
                        withholding=ganancias_wh,
                        income_tax_regimen=regimen,
                        defaults={
                            "default_tax_rate": tax_entry.default_tax_rate,
                            "start_date": tax_entry.start_date,
                            "valid_until": tax_entry.valid_until
                        }
                    )
            
            # Withholding 924 (Ingresos Brutos)
            # Dentro de tu update() después de obtener gross_wh
            gross_wh = Withholding.objects.get(pk=924)
            regimen = IncomeTaxRegimen.objects.get(pk=00)

            # Obtener la carpeta más reciente
            json_folder = os.path.join(settings.MEDIA_ROOT, "documents/supply/withholding")
            folders = sorted([f for f in os.listdir(json_folder) if os.path.isdir(os.path.join(json_folder, f))])
            if not folders:
                data = []
            else:
                latest_folder = folders[-1]
                json_file_path = os.path.join(json_folder, latest_folder, f"{latest_folder}.json")
                if os.path.exists(json_file_path):
                    with open(json_file_path, "r", encoding="utf-8") as f:
                        data = json.load(f)
                else:
                    data = []

            # Buscar el CUIT del supplier
            match = next((r for r in data if r.get("CUIT") == str(instance.document_number)), None)
            if match:
                rate = Decimal(match.get("PORCENTAJE", "0").replace(",", "."))
                start_date = datetime.date.today().replace(day=1)
                last_day = calendar.monthrange(datetime.date.today().year, datetime.date.today().month)[1]
                valid_until = datetime.date.today().replace(day=last_day)

                SupplierWithholding.objects.update_or_create(
                    supplier=instance,
                    withholding=gross_wh,
                    income_tax_regimen=regimen,
                    defaults={
                        "default_tax_rate": rate,
                        "start_date": start_date,
                        "valid_until": valid_until,
                    }
                )

        return instance

    # ------------------------------
    # REPRESENTACIÓN
    # ------------------------------
    def to_representation(self, instance):
        data = super().to_representation(instance)
        Formatter.capitalize_fields(data, ["name"], mode="title")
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

    def get_withholdings_detail(self, obj):
        qs = obj.supplierwithholding_set.select_related(
            "withholding", "income_tax_regimen"
        ).all()
        result = []
        for w in qs:
            result.append({
                "withholding": w.withholding.tax_code,
                "withholding_name": w.withholding.name,
                "income_tax_regimen": {
                    "code_regimen": w.income_tax_regimen.code_regimen if w.income_tax_regimen else None,
                    "description": w.income_tax_regimen.description if w.income_tax_regimen else None,
                },
                "tax_detail": {
                    "id": w.id,
                    "default_tax_rate": str(w.default_tax_rate),
                    "start_date": w.start_date,
                    "valid_until": w.valid_until,
                    "is_active": w.is_active,
                    "supplier": str(obj.document_number),
                }
            })
        return result
