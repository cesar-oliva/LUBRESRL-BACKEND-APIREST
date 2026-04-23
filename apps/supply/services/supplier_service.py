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
    def create_supplier(self, supplier_data, addresses_data=None, regimens_data = None):
        """
            Use case: Create Supplier
            Orquesta la creación completa de un proveedor dentro de una transacción atómica.
            Responsabilidad:
            - Delegar creación del agregado al repository
            - Garantizar consistencia transaccional
            - Manejar errores de negocio y errores inesperados
            No contiene lógica de persistencia ni reglas de dominio.
        """
        try:
            return self.repo_supplier.create_supplier_with_relations(
                supplier_data=supplier_data,
                addresses_data=addresses_data or [],
                regimens_data=regimens_data or []
            )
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
   