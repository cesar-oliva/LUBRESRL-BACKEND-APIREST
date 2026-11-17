from rest_framework import serializers
from apps.quality.models import (
    ContainmentAction,
    FindingType,
    NonConformity,
)
from apps.quality.serializers.action_serializer import CorrectiveActionSerializer


class ContainmentActionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContainmentAction
        fields = "__all__"


class NonConformitySerializer(serializers.ModelSerializer):
    complaint_implies_non_conformity = serializers.BooleanField(
        write_only=True, required=False, default=False
    )
    finding_types = serializers.PrimaryKeyRelatedField(
        many=True, queryset=FindingType.objects.filter(is_active=True)
    )
    actions = CorrectiveActionSerializer(many=True, read_only=True)
    containment_actions = ContainmentActionSerializer(many=True, read_only=True)
    age_days = serializers.ReadOnlyField()
    age_alert = serializers.ReadOnlyField()

    class Meta:
        model = NonConformity
        fields = "__all__"
        read_only_fields = (
            "reference", "validated_by", "validated_at", "closure_requested_at",
            "closed_at", "closed_by", "age_days", "age_alert", "actions",
            "containment_actions",
        )

    def validate(self, attrs):
        types = attrs.get("finding_types")
        complaint_implies_nc = attrs.pop("complaint_implies_non_conformity", False)
        if types is not None and any(t.code == FindingType.Code.COMPLAINT for t in types):
            if complaint_implies_nc and not any(
                t.code == FindingType.Code.NON_CONFORMITY for t in types
            ):
                attrs["finding_types"] = list(types) + [
                    FindingType.objects.get(code=FindingType.Code.NON_CONFORMITY)
                ]
        return attrs
