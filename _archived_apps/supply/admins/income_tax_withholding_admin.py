from django.contrib import admin
from django.db import models
from apps.supply.models.income_tax_withholding_model import IncomeTaxWithholding
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.models.tax_exemption_model import TaxExemption
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(IncomeTaxWithholding)
class IncomeTaxWithholdingAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = (
        "original_certificate_number", #número de retencion
        "get_payment_receipt_type",#codigo de comprobante
        "get_payment_issue_date", #fecha de emisión del comprobante
        "get_payment_voucher_number", #número de comprobante
        "get_payment_amount", #importe bruto del comprobante
        "get_withholding_code", #código de impuesto
        "get_supplier_regime_code", #código de régimen
        # "get_supplier_operation_code", #código de operacion (averiguar retencion)
        "get_payment_taxable_base", #base de cálculo
        "get_payment_issue_date", #fecha de emisión del retención
        "get_supplier_tax_condition", #codigo de condición
        "get_supplier_suspended_subjects", #retención aplicada a sujetos suspendidos segun
        "get_supplier_withholding_exclusion_percentage", #porcentaje de exclusión
        "get_supplier_withholding_exclusion_expiration_date", #fecha de finalización de la exclusión
        "get_supplier_document_type", #tipo de documento retenido
        "get_supplier_document_number", #número de documento del retenido
        "applied_tax_rate",
        "total_tax",
        "is_active",
    )

    @admin.display(description="tipo documento")  
    def get_supplier_document_type(self, obj):
        return obj.payment.supplier.document_type if obj.payment and obj.payment.supplier else "-"

    @admin.display(description="# documento")  
    def get_supplier_document_number(self, obj):
        return obj.payment.supplier.document_number if obj.payment and obj.payment.supplier else "-"

    @admin.display(description="fecha")  
    def get_payment_issue_date(self, obj):
        return obj.payment.issue_date  if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="tipo recibo")  
    def get_payment_receipt_type(self, obj):
        return obj.payment.receipt_type  if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="número comprobante") 
    def get_payment_voucher_number(self, obj):
        return obj.payment.voucher_number  if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="monto")  
    def get_payment_amount(self, obj):
        return obj.payment.amount if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="base de cálculo") 
    def get_payment_taxable_base(self, obj):
        return obj.payment.taxable_base  if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="condición impositiva") 
    def get_supplier_tax_condition(self, obj):
        return obj.payment.supplier.tax_condition  if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="código de retención") 
    def get_withholding_code(self, obj):
        return obj.withholding.tax_code  if obj.payment and obj.payment.supplier else "-"
    
    
    @admin.display(description="codigo de régimen") 
    def get_supplier_regime_code(self, obj):
        return obj.payment.supplier.regime_code if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="sujeto suspendido") 
    def get_supplier_suspended_subjects(self, obj):
        return obj.payment.supplier.suspended_subjects if obj.payment and obj.payment.supplier else "-"
    
    @admin.display(description="porcentaje exclusión")
    def get_supplier_withholding_exclusion_percentage(self, obj):
        if not obj.payment or not obj.payment.supplier:
            return "-"

        today = obj.payment.issue_date or None
        supplier_withholdings = SupplierWithholding.objects.filter(supplier=obj.payment.supplier)

        tax_exemption = TaxExemption.objects.filter(
            supplier_withholding__in=supplier_withholdings,
            exclusion_start_date__lte=today,
        ).filter(
            models.Q(exclusion_expiration_date__gte=today) | models.Q(exclusion_expiration_date__isnull=True)
        ).first()

        return f"{tax_exemption.exclusion_percentage}%" if tax_exemption else "0%"
    
    @admin.display(description="fecha de expiración exclusión")
    def get_supplier_withholding_exclusion_expiration_date(self, obj):
        if not obj.payment or not obj.payment.supplier:
            return "-"

        today = obj.payment.issue_date or None
        supplier_withholdings = SupplierWithholding.objects.filter(supplier=obj.payment.supplier)

        tax_exemption = TaxExemption.objects.filter(
            supplier_withholding__in=supplier_withholdings,
            exclusion_start_date__lte=today,
        ).filter(
            models.Q(exclusion_expiration_date__gte=today) | models.Q(exclusion_expiration_date__isnull=True)
        ).first()

        return tax_exemption.exclusion_expiration_date if tax_exemption else "-"