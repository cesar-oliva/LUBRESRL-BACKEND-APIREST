from django.db import models, transaction
from django.utils.timezone import now
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.models.income_tax_model import  IncomeTax

class SupplierWithholdingService:

    @staticmethod
    @transaction.atomic
    def sync_supplier_income_withholdings(supplier):
        today = now().date()
        valid_sw_ids = []
        regimens = supplier.regimens.select_related("withholding").all()
        for regimen in regimens:
            withholding = regimen.withholding
            taxes = IncomeTax.objects.filter(
                tax_condition =supplier.tax_condition,
                code_regimen = regimen,
                start_date__lte=today
            ).filter(
                models.Q(valid_until__gte=today) | models.Q(valid_until__isnull=True)
            )

            for tax in taxes:
                sw, created = SupplierWithholding.objects.update_or_create(
                    supplier=supplier,
                    withholding=withholding,
                    tax_id=tax.code_regimen,  
                    defaults={}
                )
                valid_sw_ids.append(sw.id)
        SupplierWithholding.objects.filter(supplier=supplier).exclude(id__in=valid_sw_ids).delete()
