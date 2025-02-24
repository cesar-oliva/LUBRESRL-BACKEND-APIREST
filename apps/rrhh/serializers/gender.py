from rest_framework import serializers
from common.models.gender import Gender

class SerializerGender(serializers.ModelSerializer):

    class Meta:
        model = Gender
        fields = ['id','code','description']