from django.contrib import admin
from apps.delivery.models.vehicle_model import Vehicle
from apps.delivery.resources.vehicle_resource import VehicleResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.utils.pdf_link_util import pdf_link


@admin.register(Vehicle)
class VehicleAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VehicleResource]
    list_display = (
        "license_plate",
        "brand",
        "model",
        "year",
        "chassis_number",
        "pdf_link_display",
    )
    search_fields = ("license_plate", "brand")

    class Media:
        css = {"all": ("fontawesome/css/all.min.css",)}

    def pdf_link_display(self, obj):
        return pdf_link(obj.pdf_file)

    pdf_link_display.short_description = "titulo"
