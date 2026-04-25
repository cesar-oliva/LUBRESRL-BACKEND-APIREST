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
    Servicio encargado de sincronizar las retenciones de Ingresos Brutos (IIBB)
    para todos los proveedores en base a registros externos procesados.

    Responsabilidad principal:
        - Recibir registros ya parseados (CUIT + porcentaje)
        - Mapear proveedores existentes en el sistema
        - Crear o actualizar registros de SupplierWithholding
        - Aplicar automáticamente vigencia mensual
        - Mantener sincronización de la retención fija 924

    Reglas de negocio:
        - Solo se procesa la retención con ID 924
        - La vigencia se define por mes calendario actual
        - Si el proveedor no tiene match en los registros, se ignora
    """
    
    @staticmethod
    def update_from_records(records: list) -> dict:
        """
        Sincroniza las retenciones de todos los proveedores a partir
        de una lista de registros externos.

        Flujo:
            1. Obtiene la retención fija (ID 924).
            2. Construye un mapa CUIT → registro para acceso rápido.
            3. Recorre todos los proveedores del sistema.
            4. Busca coincidencia por CUIT.
            5. Convierte y valida el porcentaje.
            6. Crea o actualiza SupplierWithholding.
            7. Aplica vigencia mensual automática.

        Args:
            records (list): Lista de registros ya parseados con estructura:
                - CUIT (str)
                - PORCENTAJE (str | float)

        Returns:
            dict:
                - updated (int): Cantidad de registros actualizados.
                - created (int): Cantidad de registros creados.

        Raises:
            AppError:
                - Si no existe la retención 924.
                - Si el formato del porcentaje es inválido.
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

        suppliers = Supplier.objects.iterator()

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