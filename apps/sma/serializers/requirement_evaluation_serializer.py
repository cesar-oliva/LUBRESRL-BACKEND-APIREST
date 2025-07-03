from rest_framework import serializers
from apps.sma.models.requirement_evaluation_model import RequirementEvaluation
from apps.sma.models.requirement_model import Requirement
from apps.sma.models.process_area_model import ProcessArea


class RequirementEvaluationSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = RequirementEvaluation
        fields = [
            'id',
            'requirement',
            'requirement_id',
            'process_area',
            'process_area_id',
            'status',
            'evidence',
            'observations',
            'evaluation_date',
            'evaluator',
        ]
    
    requirement = serializers.StringRelatedField(read_only=True)
    requirement_id = serializers.PrimaryKeyRelatedField(
        queryset=Requirement.objects.all(), source='requirement', write_only=True
    )
    process_area = serializers.StringRelatedField(read_only=True)
    process_area_id = serializers.PrimaryKeyRelatedField(
        queryset=ProcessArea.objects.all(), source='process_area', write_only=True
    )
