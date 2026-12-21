from rest_framework import serializers
from apps.supply.models.withholding_model import Withholding

class WithholdingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Withholding
        fields = ["tax_code", "name","default_tax_rate"]
