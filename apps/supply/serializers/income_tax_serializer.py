from rest_framework import serializers
from apps.supply.models.income_tax_model import IncomeTax
from apps.common.utils.formatting_util import Formatter

class IncomeTaxSerializer(serializers.ModelSerializer):
    class Meta:
        model = IncomeTax
        fields = ["id", "code_regimen", "tax_condition","default_tax_rate","start_date","valid_until","amount_not_subject"]



