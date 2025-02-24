from datetime import datetime
from rest_framework import serializers
from rrhh.models.contract import Contract

class SerializerContract(serializers.ModelSerializer):
    
    class Meta:
        model = Contract
        fields = ['company','employee','typeContract','employmentAgreement','dateStart','dateEnd','isActive']
        depth = 2 # indica que debe mostrar las relaciones
        
    