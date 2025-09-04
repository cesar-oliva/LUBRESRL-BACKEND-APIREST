from rest_framework import serializers
from apps.supply.models.supplier_withholding_model import SupplierWithholding

class SupplierWithholdingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierWithholding
        fields = "__all__"
        depth = 1