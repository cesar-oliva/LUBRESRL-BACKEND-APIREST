# apps/supply/services/supplier_service.py
import os, json, datetime, calendar
from decimal import Decimal
from django.conf import settings
from django.db import transaction
from apps.supply.repositories.supplier_repository import SupplierRepository

class SupplierService:
    def __init__(self):
        self.repo = SupplierRepository()

    @transaction.atomic
    def create_supplier(self, validated_data, regimens_data, withholdings_data, addresses_data):
        supplier = self.repo.create(**validated_data)

        # Procesar regímenes
        for regimen_code in regimens_data:
            self.repo.add_regimen(supplier, regimen_code)
            self._process_ganancias(supplier, regimen_code)

        # Procesar ingresos brutos
        self._process_gross(supplier)

        return supplier

    @transaction.atomic
    def update_supplier(self, instance, validated_data, regimens_data=None, withholdings_data=None, addresses_data=None):
        supplier = self.repo.update(instance, **validated_data)

        if regimens_data is not None:
            self.repo.clear_regimens(supplier)
            for regimen_code in regimens_data:
                print(regimen_code)
                self.repo.add_regimen(supplier, regimen_code)
        
        if addresses_data is not None:
            print(addresses_data)
            self.repo.clear_addresses(supplier)
            for address in addresses_data:
                print(address)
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
