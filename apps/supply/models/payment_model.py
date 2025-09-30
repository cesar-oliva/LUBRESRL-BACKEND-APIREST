# apps/supply/models/payment_model.py
from django.db import models
from decimal import Decimal
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .supplier_model import Supplier
from apps.supply.enums.letter_type_choice_enum import LetterTypeChoice
from apps.supply.enums.receipt_type_choice_enum import ReceiptTypeChoice
from django.utils.html import format_html_join
from apps.common.utils.pdf_link_util import pdf_link
#from apps.supply.services.withholding_service import WithholdingService
#from apps.supply.models.income_tax_withholding_model import IncomeTaxWithholding
# from apps.supply.models.gross_income_tax_withholding_model import GrossWithholding
#from apps.supply.models.income_tax_model import IncomeTax



class Payment(AbstractAudit):

    class Meta:
        app_label = "supply"
        verbose_name = "payment"
        verbose_name_plural = "payments"

    def __str__(self):
        return f"Pago {self.id} - {self.supplier.name}"

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        to_field="document_number",  
        related_name="payments"
    )
    issue_date = models.DateField(verbose_name="fecha de emisión", null=True, blank=True)
    voucher_number = models.CharField(
        max_length=16,
        blank=True,
        verbose_name="número",
    )

    receipt_type = models.IntegerField(
        choices=ReceiptTypeChoice.choices,
        default=ReceiptTypeChoice.OTHER_DOCUMENTS,
        verbose_name="tipo de recibo"
    )

    letter_type = models.CharField(
        max_length=1,
        choices=LetterTypeChoice.choices,
        default=LetterTypeChoice.LETTER_A,
        verbose_name="tipo de letra",
        blank=True
    )

    place_of_issue = models.IntegerField(default=0, verbose_name="lugar de emisión")
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="monto total", null=True, blank=True)
    subtotal_net_of_tax = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="subtotal sin impuesto", null=True, blank=True)
    taxable_base = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="base imponible", null=True, blank=True)
    net_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="importe neto", null=True, blank=True, editable=False )
    payment_method = models.CharField(max_length=50, verbose_name="forma de pago", blank=True, null=True)
    is_processed = models.BooleanField(default=False)
       
    
    
    def retentions_links(self):
        all_retentions = list(self.grossincometaxwithholding_payments.all()) + \
                         list(self.incometaxwithholding_payments.all())
        return format_html_join(
            "",
            "{}<br>",
            ((pdf_link(ret.pdf),) for ret in all_retentions if ret.pdf)
        ) or "—"

    retentions_links.short_description = "Retenciones"

    def calculate_net_amount(self):
        if not self.taxable_base:
            return None  # o Decimal('0.00'), según tu lógica

        withholding_rates = self.supplier.get_withholding_tax_rates()

        total_alicuota = sum(
            (Decimal(item["alicuota"]) / 100) for item in withholding_rates if item.get("alicuota")
        )

        net_amount = self.taxable_base * (Decimal('1.00') + total_alicuota)

        # Redondear según decimales del campo (2 decimales)
        return net_amount.quantize(Decimal('0.01'))
    
    # def calculate_tax_rate(self):
    #     self.applied_tax_rate = IncomeTax.get_default_tax_rate(
    #         code_regimen=self.code_regimen,
    #         tax_condition=self.tax_condition
    # )
        
    def calculate_sum_withholding(self):
        """
        Calcula la suma de todas las retenciones asociadas a este Payment.
        """
        total = sum([
            self.incometaxwithholding_payments.aggregate(total=models.Sum('total_tax'))['total'] or 0,
            self.grossincometaxwithholding_payments.aggregate(total=models.Sum('total_tax'))['total'] or 0,
        ])
        return total
    
    
    def save(self, *args, **kwargs):
        # Guardar inicialmente para obtener ID si es nuevo
        super().save(*args, **kwargs)
        
        # Calcular y generar retenciones
        #income
        #buscar la tasa correspondiente de acuerdo al tax_condition y el regimen
        for tax in self.supplier.withholdings:
            income_applied_tax_rate=self.calculate_income_tax_rate(),

           
       

        # # Crear retención de otro tipo
        # gross_retention = WithholdingService.create_withholding(
        #     withholding_class=GrossWithholding,
        #     payment_id=123,
        #     withholding_id=789,
        #     applied_tax_rate=2.0,
        #     total_tax=200.00
        # )
            

        # Calcular net_amount
        self.net_amount = (self.amount or 0) - self.total_withholdings

        # Guardar solo net_amount
        super().save(update_fields=["net_amount"])
        
        # --- Generar PDFs para todas las retenciones ---
        all_retentions = list(self.grossincometaxwithholding_payments.all()) + \
                        list(self.incometaxwithholding_payments.all())
        for withholding in all_retentions:
            withholding.generate_pdf()
    
    
    
    @property
    def total_withholdings(self):
        """
        Suma todas las retenciones asociadas a este payment.
        """
        return self.withholdings.aggregate(total=models.Sum('total_tax'))['total'] or 0
    
    
            
