from rest_framework import serializers
from apps.supply.models.supplier_withholding_model import SupplierWithholding


class SupplierWithholdingSerializer(serializers.ModelSerializer):
    tax_detail = serializers.SerializerMethodField()

    class Meta:
        model = SupplierWithholding
        fields = [
            "id",
            "supplier",
            "withholding",
            "tax",
            "tax_detail",   # acá incluimos lo expandido
        ]
        depth = 1

    def get_tax_detail(self, obj):
        from apps.supply.serializers.tax_serializer import (
            GrossTaxSerializer,
            IncomeTaxSerializer,
            BaseTaxSerializer,
        )
        tax = obj.tax
        if tax is None:
            return None
        if hasattr(tax, "grosstax"):  # si es GrossTax
            return GrossTaxSerializer(tax.grosstax).data
        elif hasattr(tax, "incometax"):  # si es IncomeTax
            return IncomeTaxSerializer(tax.incometax).data
        return BaseTaxSerializer(tax).data