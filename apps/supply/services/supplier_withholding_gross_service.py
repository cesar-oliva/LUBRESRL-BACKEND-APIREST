from datetime import date
import calendar
from decimal import Decimal

from apps.common.exceptions.errors import AppError
from apps.supply.models.withholding_model import Withholding
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.models.supplier_model import Supplier
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen


class SupplierWithholdingGrossService:
    """
    Servicio encargado de actualizar o crear las retenciones de tipo
    Ingresos Brutos (retención fija 924) para todos los proveedores.

    Responsabilidad:
    - Procesar registros ya parseados (CUIT + porcentaje)
    - Mapear proveedores existentes en el sistema
    - Crear o actualizar SupplierWithholding para la retención 924
    - Aplicar vigencia mensual automática (inicio/fin de mes)
    """

    @staticmethod
    def update_from_records(records: list) -> dict:
        """
        Procesa una lista de registros de retenciones y actualiza
        la información de SupplierWithholding para todos los proveedores.
        """
        gross_income_wh = Withholding.objects.filter(pk=924).first()
        if not gross_income_wh:
            raise AppError(
                message="No existe la retención 924",
                code="withholding_not_found",
                status=500,
            )
        regime = None 
        
        record_map = {
            str(r.get("CUIT")): r
            for r in records
            if r.get("CUIT")
        }

        suppliers = Supplier.objects.all()

        updated, created = 0, 0

        today = date.today()
        start_date = today.replace(day=1)
        last_day = calendar.monthrange(today.year, today.month)[1]
        valid_until = today.replace(day=last_day)

        for supplier in suppliers:

            match = record_map.get(str(supplier.document_number))
            if not match:
                continue

            try:
                rate = Decimal(str(match.get("PORCENTAJE", "0")).replace(",", "."))
            except Exception:
                raise AppError(
                    message="Error al convertir porcentaje",
                    code="invalid_rate_format",
                    status=422,
                    details={"value": match.get("PORCENTAJE")},
                )

            _, was_created = SupplierWithholding.objects.update_or_create(
                supplier=supplier,
                withholding=gross_income_wh,
                income_tax_regimen=regime,
                defaults={
                    "default_tax_rate": rate,
                    "start_date": start_date,
                    "valid_until": valid_until,
                },
            )

            if was_created:
                created += 1
            else:
                updated += 1

        return {
            "updated": updated,
            "created": created,
        }