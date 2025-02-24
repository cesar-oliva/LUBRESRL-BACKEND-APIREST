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
        fields = ['dni','fullName','firstName','lastName','birthDate','age','phone','email','cuil','gender','isActive']
        depth = 1 # indica que debe mostrar las realaciones

    def getGender(self, obj):
        return obj.gender.description  # Accede al campo 'description' del modelo Gender    
    
    def getAge(self, obj):
        return obj.getAge()
    
    def getFullName(self, obj):
        return obj.getFullName()