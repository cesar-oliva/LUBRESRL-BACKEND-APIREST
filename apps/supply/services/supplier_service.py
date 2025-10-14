import logging
from django.db import transaction
from django.forms import ValidationError
from apps.supply.repositories.supplier_repository import SupplierRepository
from apps.supply.repositories.supplier_withholding_repository import SupplierWithholdingRepository
from apps.supply.repositories.withholding_repository import WithholdingRepository
 

logger = logging.getLogger(__name__)

class SupplierService:
    def __init__(self):
        self.repo_supplier = SupplierRepository()
        self.repo_supplier_withholding = SupplierWithholdingRepository()
        self.repo_withholding = WithholdingRepository()

    @transaction.atomic
    def create_supplier(self, supplier_data, addresses_data, regimens_data = None):
        try:
            if not addresses_data:
                raise ValidationError({"addresses": "At least one address is required"})
            
            created_supplier = self.repo_supplier.create(**supplier_data)
            
            if addresses_data is not None:
                self.repo_supplier.add_address(
                    supplier=created_supplier,
                    addresses_data=addresses_data
                )
            if regimens_data is not None:
                self.repo_supplier.add_regimens(
                    supplier=created_supplier,
                    regimens_data=regimens_data
                )
                
            self.repo_supplier.add_wittholdings(
                supplier=created_supplier,
                regimens_data=regimens_data
            )
                
            return created_supplier
        except ValidationError as e:
            logger.warning(f"Validation error creating supplier: {e}")
            raise  

        except Exception as e:
            logger.error(f"Unexpected error creating supplier: {e}", exc_info=True)
            raise ValidationError({
                "non_field_error": f"Error inesperado al crear el proveedor: {e}"
            })

    @transaction.atomic
    def update_supplier(self, instance, supplier_data,  addresses_data, regimens_data = None):
        try:
            update_supplier = self.repo.update(instance, **supplier_data)
            
            if regimens_data is not None:
                self.repo.clear_regimens(update_supplier)
                for regimen_code in regimens_data:
                    self.repo.add_regimen(update_supplier, regimen_code)
                    
                # self.repo.add_wittholdings(
                #     supplier=update_supplier,
                #     regimens_data=regimens_data
                # )

            if addresses_data is not None:
                self.repo.clear_addresses(update_supplier)
                for address in addresses_data:
                    self.repo.add_address(update_supplier, address)
                    
            self.repo_supplier.update_wittholdings(
                supplier=update_supplier,
                regimens_data=regimens_data
            )

            return update_supplier

        except ValidationError as e:
            logger.warning(f"Validation error updating supplier: {e}")
            raise

        except Exception as e:
            logger.error(f"Unexpected error updating supplier: {e}", exc_info=True)
            raise ValidationError({
                "non_field_error": f"Error inesperado al actualizar el proveedor: {str(e)}"
            })
   