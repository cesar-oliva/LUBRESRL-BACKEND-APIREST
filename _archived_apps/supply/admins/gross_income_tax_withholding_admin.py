from django.contrib import admin
from apps.supply.models.gross_income_tax_withholding_model import GrossIncomeTaxWithholding
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(GrossIncomeTaxWithholding)
class GrossIncomeTaxWithholdingAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = (
    "original_certificate_number",
    "get_payment_issue_date",
    "get_supplier_document_type",
    "get_supplier_document_number",
    "get_payment_receipt_type",
    "get_payment_letter_type",
    "get_payment_code_place_of_issue",
    "get_payment_taxable_base",
    "applied_tax_rate",
    "total_tax",
    "is_active",
)

    @admin.display(description="Tipo documento")  # el texto que querés en la columna
    def get_supplier_document_type(self, obj):
        return obj.payment.supplier.document_type if obj.payment and obj.payment.supplier else "-"

    @admin.display(description="# documento")  # el texto que querés en la columna
    def get_supplier_document_number(self, obj):
        return obj.payment.supplier.document_number if obj.payment and obj.payment.supplier else "-"

    @admin.display(description="Fecha")  # el texto que querés en la columna
    def get_payment_issue_date(self, obj):
        return obj.payment.issue_date  if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="Tipo Recibo")  # el texto que querés en la columna
    def get_payment_receipt_type(self, obj):
        return obj.payment.receipt_type  if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="Tipo Letra")  # el texto que querés en la columna
    def get_payment_letter_type(self, obj):
        return obj.payment.letter_type  if obj.payment and obj.payment.supplier else " "
    
    @admin.display(description="Código Lugar Emisión")  # el texto que querés en la columna
    def get_payment_code_place_of_issue(self, obj):
        return obj.payment.code_place_of_issue if obj.payment and obj.payment.supplier else " "
    
    @admin.display(description="Base de Cálculo")  # el texto que querés en la columna
    def get_payment_taxable_base(self, obj):
        return obj.payment.taxable_base  if obj.payment and obj.payment.supplier else " "
    
