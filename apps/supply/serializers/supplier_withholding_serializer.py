from rest_framework import serializers
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.serializers.withholding_serializer import WithholdingSerializer
from apps.supply.serializers.tax_exemption_serializer import TaxExemptionSerializer
from apps.supply.serializers.income_tax_regimen_serializer import IncomeTaxRegimenSerializer
from apps.supply.models.income_tax_model import IncomeTax 

class SupplierWithholdingSerializer(serializers.ModelSerializer):
    withholding = WithholdingSerializer(read_only=True)
    income_tax_regimen = IncomeTaxRegimenSerializer(read_only=True)
    tax_exemption = TaxExemptionSerializer(read_only=True)
    amount_not_subject = serializers.SerializerMethodField()

    class Meta:
        model = SupplierWithholding
        fields = [
            "id",
            "withholding",
            "income_tax_regimen",
            "default_tax_rate",
            "start_date",
            "valid_until",
            "tax_exemption",
            "amount_not_subject",
        ]


    def get_amount_not_subject(self, obj):
        if obj.income_tax_regimen:
            income_tax = IncomeTax.objects.filter(code_regimen=obj.income_tax_regimen.code_regimen).first()
            if income_tax:
                return income_tax.amount_not_subject
        return None