from rest_framework import serializers
from rrhh.models.contract import Contract

class SerializerContract(serializers.ModelSerializer):
    # Definir un campo extra para la edad (age)
    antique = serializers.SerializerMethodField()
    
    class Meta:
        model = Contract
        fields = ['company','employee','type_contract','labor_agreement','date_start','date_end','antique','is_Active']
        depth = 2 # indica que debe mostrar las realaciones
        
    def get_vacation(self):
        if datetime.now().year - self.date_start.year < 5:
            return  14
        if datetime.now().year - self.date_start.year < 10:
            return  21
        if datetime.now().year - self.date_start.year < 20:
            return  28
        if datetime.now().year - self.date_start.year >= 20:
            return  35

    def get_antique(self):
        if self.is_Active:
            return str(datetime.now().year - self.date_start.year)+" years"
        else:
            return str(self.date_end.year - self.date_start.year)+" years"
        
    def set_vacation(self):
        return get_vacation()
        