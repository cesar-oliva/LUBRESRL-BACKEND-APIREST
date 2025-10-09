import os, json, datetime, calendar
import logging
from decimal import Decimal
from django.conf import settings
from django.db import transaction
from django.forms import ValidationError
from apps.supply.repositories.supplier_repository import SupplierRepository
from apps.supply.repositories.supplier_address_repository import SupplierAddressRepository
from apps.common.repositories.address_repository import AddressRepository
from apps.supply.repositories.supplier_regimen_repository import SupplierRegimenRepository

logger = logging.getLogger(__name__)

class SupplierService:
    def __init__(self):
        self.repo_supplier = SupplierRepository()
        self.repo_address = AddressRepository()
        self.repo_supplier_address = SupplierAddressRepository()
        self.repo_supplier_regimens = SupplierRegimenRepository()

    @transaction.atomic
    def create_supplier(self, validated_data, addresses_data, regimens_data = None):
        created_supplier = self.repo_supplier.create(**validated_data)        
        logger.info(f"addresses_data: {addresses_data}")
        
        if not addresses_data:
            raise ValidationError({"addresses": "At least one address is required"})
        
        for item in addresses_data:
            address_data = item.pop('address')
            created_address = self.repo_address.create(**address_data) 
            self.repo_supplier_address.create(
                supplier = created_supplier,     
                address = created_address,       
                is_primary = item.get('is_primary', False),
                address_type = item.get('address_type')
            )
        
        for regimen_code in regimens_data:
            logger.info(f"regimen_code: {regimen_code}")
            self.repo_supplier_regimens.create(
                supplier = created_supplier, 
                income_tax_regimen = regimen_code)

        return created_supplier

    @transaction.atomic
    def update_supplier(self, instance, validated_data):
        regimens_data = validated_data.pop("regimens_input", [])
        addresses_data = validated_data.pop("addresses_input", [])
        withholdings_data = validated_data.pop("withholdings_input", [])
        supplier = self.repo.update(instance, **validated_data)

        if regimens_data is not None:
            self.repo.clear_regimens(supplier)
            for regimen_code in regimens_data:
                self.repo.add_regimen(supplier, regimen_code)
        
        if addresses_data is not None:
            self.repo.clear_addresses(supplier)
            for address in addresses_data:
                self.repo.add_address(supplier, address)

        # if withholdings_data is not None:
        #     self.repo.clear_withholdings(supplier)
        #     for withholding_id in withholdings_data:
        #         self.repo.add_withholding(supplier, withholding_id)
                
        #self._process_gross(supplier)
        return supplier

    # Métodos auxiliares
    def _process_income(self, supplier, regimen_code):
        # lógica de retenciones/ingresos según regimen
        pass

    def _process_gross(self, supplier):
        # lógica para calcular bruto
        pass

    # --- Helpers privados ---
    def _process_income(self, supplier, regimen_code):
        income_wh = self.repo.get_withholding(217)
        tax_entry = self.repo.get_income_tax(regimen_code, supplier.tax_condition)
        if tax_entry:
            self.repo.upsert_supplier_withholding(
                supplier,
                income_wh,
                regimen_code,
                {
                    "default_tax_rate": tax_entry.default_tax_rate,
                    "start_date": tax_entry.start_date,
                    "valid_until": tax_entry.valid_until,
                },
            )

    def _process_gross(self, supplier):
        gross_wh = self.repo.get_withholding(924)
        data = self._load_latest_json()
        match = next((r for r in data if r.get("CUIT") == str(supplier.document_number)), None)
        if match:
            rate = Decimal(match.get("PORCENTAJE", "0").replace(",", "."))
            today = datetime.date.today()
            start_date = today.replace(day=1)
            last_day = calendar.monthrange(today.year, today.month)[1]
            valid_until = today.replace(day=last_day)

            self.repo.upsert_supplier_withholding(
                supplier,
                gross_wh,
                None,
                {
                    "default_tax_rate": rate,
                    "start_date": start_date,
                    "valid_until": valid_until,
                },
            )

    def _load_latest_json(self):
        folder = os.path.join(settings.MEDIA_ROOT, "documents/supply/withholding")
        folders = sorted([f for f in os.listdir(folder) if os.path.isdir(os.path.join(folder, f))])
        if not folders:
            return []
        latest_folder = folders[-1]
        file_path = os.path.join(folder, latest_folder, f"{latest_folder}.json")
        if not os.path.exists(file_path):
            return []
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
