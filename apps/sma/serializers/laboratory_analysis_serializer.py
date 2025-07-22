from rest_framework import serializers
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis

class LaboratoryAnalysisSerializer(serializers.ModelSerializer):

    class Meta:
        model = LaboratoryAnalysis
        fields = '__all__'

        