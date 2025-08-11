from rest_framework import serializers
from apps.rrhh.models.employee_model import Employee
from apps.common.models.gender_model import Gender


class SerializerEmployee(serializers.ModelSerializer):
    age = serializers.SerializerMethodField()
    gender = serializers.SerializerMethodField()
    full_name = serializers.SerializerMethodField()
    id = serializers.CharField(source="dni")  # mapear 'id' a 'cuil'

    class Meta:
        model = Employee
        fields = [
            "id",
            "image",
            "full_name",
            "birth_date",
            "age",
            "phone",
            "email",
            "cuil",
            "gender",
            "is_active",
        ]
        depth = 1  # indica que debe mostrar las realaciones

    def get_gender(self, obj):
        return obj.gender.description

    def get_age(self, obj):
        return obj.get_age()

    def get_full_name(self, obj):
        return obj.get_full_name()
