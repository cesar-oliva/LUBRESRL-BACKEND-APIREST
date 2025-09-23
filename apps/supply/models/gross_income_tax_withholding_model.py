
from django.db import models
from apps.supply.abstracts.withholding_document_base_abstract import AbstractWithholdingDocument
from django.conf import settings
import os
from apps.common.utils.render_to_pdf_util import render_to_pdf
from apps.common.utils.media_path_builder_util import MediaPathBuilder

class GrossIncomeTaxWithholding(AbstractWithholdingDocument):
    
    class Meta:
        app_label = "supply"
        verbose_name = "gross income tax withholding"
        verbose_name_plural = "gross income tax withholdings"

    def __str__(self):
        return f"Gross Income Tax - {self.original_certificate_number}"
    
    def save(self, *args, **kwargs):
        if not self.withholding_id:
            from apps.supply.models import Withholding
            gross_withholding = Withholding.objects.get(id=924)
            self.withholding = gross_withholding

        super().save(*args, **kwargs)
    
    
    def generate_pdf(self):
        builder = MediaPathBuilder(
            base_folder="documents",
            app_name="withholdings/gross",
            allowed_extensions=["pdf"]
        )
        relative_path = builder(self, "certificado.pdf")
        absolute_path = os.path.join(settings.MEDIA_ROOT, relative_path)
        
        context = self.payment.get_withholding_context(self)

        render_to_pdf(
            template_src="withholdings/gross_certificate.html",
            context_dict={"retention": self},
            output_path=absolute_path
        )

        self.pdf.name = relative_path
        super().save(update_fields=["pdf"])

