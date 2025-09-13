# apps/supply/services/withholding_service.py
from decimal import Decimal, ROUND_HALF_UP
from django.db import transaction
from django.utils import timezone

from apps.supply.models.withholding_model import Withholding
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.models.payment_model import Payment
from apps.supply.models.payment_withholding_model import PaymentWithholding
from apps.supply.models.income_tax_withholding_model import IncomeTaxWithholding
from apps.supply.models.gross_income_tax_withholding_model import GrossIncomeTaxWithholding

WITHHOLDING_NAME_GANANCIAS = "ganancias"
WITHHOLDING_NAME_IIBB = "ingresos brutos"

BRANCH_CODE = "0000"  # Podés parametrizar según sucursal

def _decimal(value) -> Decimal:
    if value is None:
        return Decimal("0.00")
    if isinstance(value, Decimal):
        return value
    return Decimal(str(value))

def _round_money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def _get_withholding_by_name(name: str) -> Withholding | None:
    try:
        return Withholding.objects.get(name__iexact=name.strip())
    except Withholding.DoesNotExist:
        return None

def _get_applicable_rate(supplier, withholding: Withholding) -> Decimal:
    today = timezone.now().date()
    try:
        sw = SupplierWithholding.objects.get(supplier=supplier, withholding=withholding)
        if sw.valid_until is None or sw.valid_until >= today:
            return _decimal(sw.applied_tax_rate)
    except SupplierWithholding.DoesNotExist:
        pass
    return _decimal(withholding.default_tax_rate)

def _calc_base(payment: Payment) -> Decimal:
    return _decimal(payment.taxable_base if payment.taxable_base is not None else payment.amount)

def _generate_document_number(cls):
    """
    Genera número de documento de 16 dígitos según AbstractWithholdingDocument:
    BRANCH(4) + YEAR(4) + SEQUENCE(8)
    """
    year = str(timezone.now().year)
    count = cls.objects.filter(number__startswith=f"{BRANCH_CODE}{year}").count() + 1
    sequence = f"{count:08d}"  # 8 dígitos
    return f"{BRANCH_CODE}{year}{sequence}"

@transaction.atomic
def create_or_update_payment_withholdings_and_documents(payment_id: int) -> None:
    payment = Payment.objects.select_related("supplier").get(id=payment_id)
    if payment.amount is None and payment.taxable_base is None:
        return

    base = _calc_base(payment)
    PaymentWithholding.objects.filter(payment=payment).delete()
    total_retenido = Decimal("0.00")

    # ===== GANANCIAS =====
    w_gcias = _get_withholding_by_name(WITHHOLDING_NAME_GANANCIAS)
    if w_gcias:
        rate = _get_applicable_rate(payment.supplier, w_gcias)
        amount = _round_money(base * rate / Decimal("100"))
        if amount > 0:
            PaymentWithholding.objects.create(payment=payment, withholding=w_gcias, amount=amount)
            total_retenido += amount

            # Documento IncomeTaxWithholding
            try:
                sw_gcias = SupplierWithholding.objects.get(supplier=payment.supplier, withholding=w_gcias)
            except SupplierWithholding.DoesNotExist:
                sw_gcias = None

            IncomeTaxWithholding.objects.create(
                supplier_withholding=sw_gcias,
                issue_date=payment.issue_date or timezone.now().date(),
                amount=amount,
                base_calculation=base,
                applied_tax_rate=rate,
                number=_generate_document_number(IncomeTaxWithholding),
                document_type=sw_gcias.withholding.document_type if sw_gcias else 1,  # Default CUIT
                receipt_type=1  # Default OTHER_DOCUMENTS
            )

    # ===== IIBB =====
    w_iibb = _get_withholding_by_name(WITHHOLDING_NAME_IIBB)
    if w_iibb:
        rate = _get_applicable_rate(payment.supplier, w_iibb)
        amount = _round_money(base * rate / Decimal("100"))
        if amount > 0:
            PaymentWithholding.objects.create(payment=payment, withholding=w_iibb, amount=amount)
            total_retenido += amount

            try:
                sw_iibb = SupplierWithholding.objects.get(supplier=payment.supplier, withholding=w_iibb)
            except SupplierWithholding.DoesNotExist:
                sw_iibb = None

            GrossIncomeTaxWithholding.objects.create(
                supplier_withholding=sw_iibb,
                issue_date=payment.issue_date or timezone.now().date(),
                amount=amount,
                base_calculation=base,
                applied_tax_rate=rate,
                letter_type="A",
                place_of_issue=0,
                number_receipt=0,
                number=_generate_document_number(GrossIncomeTaxWithholding),
                document_type=sw_iibb.withholding.document_type if sw_iibb else 1,
                receipt_type=1
            )

    # Actualizar net_amount
    payment.net_amount = _round_money(_decimal(payment.amount) - total_retenido) if payment.amount else _round_money(base - total_retenido)
    payment.save(update_fields=["net_amount"])
