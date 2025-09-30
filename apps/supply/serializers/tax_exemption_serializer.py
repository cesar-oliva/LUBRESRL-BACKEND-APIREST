from rest_framework import serializers
from apps.supply.models.tax_exemption_model import TaxExemption 

class TaxExemptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaxExemption 
        fields = ["exclusion_percentage", "exclusion_start_date","exclusion_expiration_date"]

