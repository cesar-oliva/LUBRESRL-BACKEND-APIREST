from rest_framework import serializers
from api.models.models_departament import Departament

class SerializerDepartament(serializers.ModelSerializer):
    class Meta:
        model = Departament
        fields = '__all__'