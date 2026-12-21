from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.payment_model import Payment
from apps.supply.models.withholding_model import Withholding


class AbstractWithholdingDocument(AbstractAudit):
    class Meta:
        abstract = True
        ordering = ["-number"]

    def __str__(self):
        return str(self.number)

    
    payment = models.ForeignKey(
        Payment,
        on_delete=models.CASCADE,
        related_name='%(class)s_payments',
        null=True, blank=True
    )
    
    withholding = models.OneToOneField(
        Withholding,
        on_delete=models.CASCADE,
        related_name='%(class)s_withholdings',
        editable=False
    )
    
    original_certificate_number = models.CharField(
        max_length=14,
        verbose_name="certificado original",
        blank=True,
        null=True
    )

    applied_tax_rate = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, blank=False, null=False, verbose_name="alícuota aplicada"
    )
    total_tax = models.DecimalField(
        default=0.00,
        max_digits=15,
        decimal_places=2,
        verbose_name="total retenido"
    )

    pdf_file= models.FileField(
        upload_to="documents/withholdings/tmp/",  # valor por defecto, se sobrescribe en hijos
        null=True,
        blank=True,
        verbose_name="Certificado PDF"
    )
  
    def save(self, *args, **kwargs):
        creating = self._state.adding
        if not self.original_certificate_number:
            branch_code = "0000"
            year = str(self.payment.issue_date.year)

            count = self.__class__.objects.filter(
                original_certificate_number__startswith=f"{branch_code}{year}"
            ).count() + 1

            sequence = f"{count:04d}"  
            self.original_certificate_number = f"{branch_code}{year}{sequence}"

        super().save(*args, **kwargs)
        
        if creating or not self.pdf:
            self.generate_pdf()

    def generate_pdf(self):
        """Método abstracto: cada hijo lo debe implementar."""
        raise NotImplementedError("Cada subclase debe implementar su propio generate_pdf()")
    
    def get_year(self):
        return self.date.year

    def get_month(self):
        return self.date.month
    
   