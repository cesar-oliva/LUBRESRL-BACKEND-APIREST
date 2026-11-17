from rest_framework import serializers
from apps.quality.models import CorrectiveAction, EffectivenessVerification
from apps.quality.services.non_conformity_service import reschedule_action


class EffectivenessVerificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = EffectivenessVerification
        fields = "__all__"
        read_only_fields = ("verified_by", "evaluated_at")

    def validate(self, attrs):
        action = self.instance.action if self.instance else attrs.get("action")
        if action and action.status != CorrectiveAction.Status.IMPLEMENTED:
            raise serializers.ValidationError(
                "La eficacia solo puede verificarse después de implementar la acción."
            )
        return attrs


class CorrectiveActionSerializer(serializers.ModelSerializer):
    is_overdue = serializers.ReadOnlyField()

    class Meta:
        model = CorrectiveAction
        fields = "__all__"
        read_only_fields = ("original_due_date", "implemented_at", "is_overdue")

    def validate(self, attrs):
        due_date = attrs.get("due_date", getattr(self.instance, "due_date", None))
        original = getattr(self.instance, "original_due_date", None)
        if original and due_date < original:
            raise serializers.ValidationError(
                {"due_date": "No puede ser anterior al plazo original."}
            )
        return attrs

    def update(self, instance, validated_data):
        request = self.context.get("request")
        if "due_date" in validated_data and validated_data["due_date"] != instance.due_date:
            justification = self.context.get("reschedule_justification")
            return reschedule_action(
                instance,
                validated_data["due_date"],
                justification,
                request.user,
            )
        if validated_data.get("status") == CorrectiveAction.Status.IMPLEMENTED:
            from django.utils import timezone
            instance.implemented_at = timezone.now()
        return super().update(instance, validated_data)

