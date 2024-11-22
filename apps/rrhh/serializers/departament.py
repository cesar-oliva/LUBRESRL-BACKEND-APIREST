from rest_framework import serializers
from rrhh.models.departament import Departament

class SerializerDepartament(serializers.ModelSerializer):
    class Meta:
        model = Departament
        fields = '__all__'