from rest_framework import serializers
from rrhh.models.employee import Employee
from .gender import Gender

class SerializerEmployee(serializers.ModelSerializer):
    # Definir un campo extra para la edad (age)
    age = serializers.SerializerMethodField()
    # Usar GenderSerializer para incluir la descripción del género
    gender = serializers.SerializerMethodField()
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = ['id','dni','full_name','first_name','last_name','birth_date','age','phone','email','cuil','gender','is_Active']
        depth = 1 # indica que debe mostrar las realaciones

    def get_gender(self, obj):
        return obj.gender.description  # Accede al campo 'description' del modelo Gender    
    
    def get_age(self, obj):
        return obj.get_age()
    
    def get_full_name(self, obj):
        return obj.get_full_name()