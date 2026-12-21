from rest_framework import serializers
from apps.requirement.models.requirement_evaluation_model import (
    RequirementEvaluation,
)
from apps.requirement.models.requirement_regulatory_model import (
    RequirementRegulatory,
)


class RequirementEvaluationSerializer(serializers.ModelSerializer):

    class Meta:
        model = RequirementEvaluation
        fields = [
            "id",
            "requirement",
            "requirement_id",
            "process_area",
            "process_area_id",
            "status",
            "evidence",
            "observations",
            "evaluation_date",
            "evaluator",
        ]

    requirement = serializers.StringRelatedField(read_only=True)
    requirement_id = serializers.PrimaryKeyRelatedField(
        queryset=RequirementRegulatory.objects.all(),
        source="requirement",
        write_only=True,
    )
