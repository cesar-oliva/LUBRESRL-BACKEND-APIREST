from django.contrib import admin
from apps.supply.models.payment_model import Payment
from apps.supply.resources.payment_resource import PaymentResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(Payment)
class PaymentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [PaymentResource]
    list_display = ("supplier","issue_date","voucher_number","taxable_base","net_amount","payment_method", "is_processed")
    
    

    
    

