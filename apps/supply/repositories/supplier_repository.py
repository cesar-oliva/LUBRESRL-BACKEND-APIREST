from apps.supply.models import Supplier
import logging
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.repositories.withholding_repository import WithholdingRepository
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository
from apps.common.repositories.address_repository import AddressRepository
from apps.supply.repositories.supplier_address_repository import SupplierAddressRepository
from apps.supply.repositories.supplier_regimen_repository import SupplierRegimenRepository
from apps.supply.repositories.supplier_withholding_repository import SupplierWithholdingRepository
from apps.supply.repositories.income_tax_repository import IncomeTaxRepository



logger = logging.getLogger(__name__)

class SupplierRepository(DjangoRepository[Supplier]):
    def __init__(self):
        super().__init__(Supplier)
        self.repo_supplier_regimens = SupplierRegimenRepository()
        self.repo_supplier_address = SupplierAddressRepository()
        self.repo_address = AddressRepository()
        self.repo_supplier_withholding = SupplierWithholdingRepository()
        self.repo_withholding = WithholdingRepository()
        self.repo_income_tax = IncomeTaxRepository()
    
    def create_supplier_with_relations(self, supplier_data, addresses_data, regimens_data):
        supplier = self.create(**supplier_data)

        if addresses_data:
            self.repo_supplier_address.create(supplier, addresses_data)

        if regimens_data:
            self.repo_supplier_regimens.create(supplier, regimens_data)
            self.repo_supplier_withholding.add_wittholdings(supplier, regimens_data)

        return supplier
    
    def get_by_id(self, document_number: str) -> Supplier:
        return self.model.objects.get(document_number=document_number)
    
    def exists_by_document_number(document_number: str) -> bool:
        return Supplier.objects.filter(document_number=document_number).exists()
    
    def add_regimens(self, supplier: Supplier, regimens_data: dict):
        self.clear_regimens(supplier)
        created_regimens = []
        for regimen_code in regimens_data:
            logger.info(f"regimen_code: {regimen_code}")
            regimen = self.repo_supplier_regimens.create(
                supplier = supplier, 
                income_tax_regimen = regimen_code)
            created_regimens.append(regimen)
        return created_regimens
    
    def add_address(self, supplier: Supplier, addresses_data: dict):
        created_addresses = []
        for item in addresses_data:
            address_data = item.pop('address')
            address = self.repo_address.create(**address_data) 
            self.repo_supplier_address.create(
                supplier = supplier,     
                address = address,       
                is_primary = item.get('is_primary', False),
                address_type = item.get('address_type')
            )
            created_addresses.append(address)
        return created_addresses
    
    def clear_regimens(self, supplier: Supplier):
        supplier.supplier_regimens.all().delete()
    
    def add_wittholdings(self, supplier: Supplier, regimens_data: dict):
        created_withholdings = []
        for withholding in self.repo_withholding.list() :
            if withholding.tax_code == 217:
                for regimen_code in regimens_data:
                    if supplier.tax_condition in (TaxConditionChoice.REGISTERED, TaxConditionChoice.NOT_REGISTERED):
                        print("regimen",regimen_code)
                        income_tax = self.repo_income_tax.get_by_regimen_and_condition(regimen_code=regimen_code,tax_condition=supplier.tax_condition)
                        print("incometax",income_tax.default_tax_rate)
                        supplier_withholding = self.repo_supplier_withholding.create(
                            supplier = supplier,
                            withholding = withholding,
                            income_tax_regimen = regimen_code,
                            default_tax_rate = income_tax.default_tax_rate,
                            start_date = income_tax.start_date,
                            valid_until  = income_tax.valid_until
                        )   
                        created_withholdings.append(supplier_withholding)
            else:
                supplier_withholding = self.repo_supplier_withholding.create(
                    supplier = supplier,
                    withholding = withholding,    
                ) 
                created_withholdings.append(supplier_withholding)
            
        return created_withholdings
    
