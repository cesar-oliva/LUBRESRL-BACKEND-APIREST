from datetime import datetime
from rest_framework import serializers
from rrhh.models.contract import Contract

class SerializerContract(serializers.ModelSerializer):
    
    class Meta:
        model = Contract
        fields = ['company','employee','type_contract','employment_agreement','start_date','end_date','is_Active']
        depth = 2 # indica que debe mostrar las relaciones
        
    