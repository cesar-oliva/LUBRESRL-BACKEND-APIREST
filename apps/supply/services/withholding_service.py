from django.db import transaction
from apps.supply.models.withholding_model import Withholding
from apps.supply.utils.whithholding_util import WithholdingUtils

class WithholdingService:
    def __init__(self):
        self.utils = WithholdingUtils(minimo_no_imponible=15000)

    @transaction.atomic
    def crear_retencion_iibb(self, proveedor, base_imponible, fecha, user):
        alicuota = proveedor.alicuota_iibb
        monto_retencion = self.utils.calcular_retencion_iibb(base_imponible, alicuota)

        numero = self._generar_numero_incremental()
        return Withholding.objects.create(
            proveedor=proveedor,
            base_imponible=base_imponible,
            alicuota=alicuota,
            monto_retencion=monto_retencion,
            numero=numero,
            fecha=fecha,
            creado_por=user,
        )

    def _generar_numero_incremental(self):
        last = Withholding.objects.order_by("-numero").first()
        return (last.numero + 1) if last else 1
