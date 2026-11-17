from datetime import date, timedelta

from django.db.models import F
from django.utils import timezone
from rest_framework import decorators, response, status, viewsets
from rest_framework.exceptions import ValidationError

from apps.quality.models import (
    ContainmentAction,
    CorrectiveAction,
    EffectivenessVerification,
    FindingType,
    NonConformity,
)
from apps.quality.serializers.action_serializer import (
    CorrectiveActionSerializer,
    EffectivenessVerificationSerializer,
)
from apps.quality.serializers.finding_type_serializer import FindingTypeSerializer
from apps.quality.serializers.history_serializer import (
    DueDateChangeSerializer,
    NonConformityHistorySerializer,
)
from apps.quality.serializers.non_conformity_serializer import (
    ContainmentActionSerializer,
    NonConformitySerializer,
)
from apps.quality.services.non_conformity_service import (
    close_finding,
    record_history,
    validate_finding,
)


class FindingTypeViewSet(viewsets.ModelViewSet):
    queryset = FindingType.objects.all()
    serializer_class = FindingTypeSerializer


class NonConformityViewSet(viewsets.ModelViewSet):
    queryset = NonConformity.objects.prefetch_related("finding_types", "actions")
    serializer_class = NonConformitySerializer

    def perform_create(self, serializer):
        instance = serializer.save()
        record_history(instance, "created", self.request.user)

    def perform_update(self, serializer):
        before = self.get_object()
        old_values = {
            field: getattr(before, field) for field in
            ("priority", "status", "assigned_to_id", "root_cause_analysis")
        }
        instance = serializer.save()
        for field in ("priority", "status", "assigned_to_id", "root_cause_analysis"):
            old = old_values[field]
            new = getattr(instance, field)
            if old != new:
                record_history(instance, "updated", self.request.user, field, old, new)

    @decorators.action(detail=True, methods=["post"])
    def validate_finding(self, request, pk=None):
        instance = self.get_object()
        assigned_to = request.data.get("assigned_to")
        if assigned_to:
            from apps.rrhh.models.employee_model import Employee
            assigned_to = Employee.objects.get(pk=assigned_to)
        instance = validate_finding(
            instance, request.user, request.data.get("priority", instance.priority),
            assigned_to,
        )
        return response.Response(self.get_serializer(instance).data)

    @decorators.action(detail=True, methods=["post"])
    def close(self, request, pk=None):
        try:
            instance = close_finding(self.get_object(), request.user)
        except Exception as exc:
            raise ValidationError(str(exc)) from exc
        return response.Response(self.get_serializer(instance).data)

    @decorators.action(detail=True, methods=["get"])
    def history(self, request, pk=None):
        serializer = NonConformityHistorySerializer(
            self.get_object().history.all(), many=True
        )
        return response.Response(serializer.data)

    @decorators.action(detail=True, methods=["post"])
    def containment(self, request, pk=None):
        serializer = ContainmentActionSerializer(
            data={**request.data, "non_conformity": self.get_object().pk}
        )
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()
        record_history(self.get_object(), "containment_registered", request.user)
        return response.Response(
            ContainmentActionSerializer(instance).data, status=status.HTTP_201_CREATED
        )

    @decorators.action(detail=True, methods=["post"])
    def escalate(self, request, pk=None):
        instance = self.get_object()
        if not request.data.get("justification"):
            raise ValidationError({"justification": "La elevación requiere justificación."})
        old = instance.status
        instance.status = NonConformity.Status.ESCALATED
        instance.save(update_fields=["status", "updated_date"])
        record_history(instance, "escalated", request.user, "status", old, instance.status,
                       request.data["justification"])
        return response.Response(self.get_serializer(instance).data)


class CorrectiveActionViewSet(viewsets.ModelViewSet):
    queryset = CorrectiveAction.objects.select_related("non_conformity")
    serializer_class = CorrectiveActionSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["reschedule_justification"] = self.request.data.get("reschedule_justification")
        return context

    def perform_update(self, serializer):
        instance = serializer.save()
        if instance.status == CorrectiveAction.Status.IMPLEMENTED:
            instance.non_conformity.status = NonConformity.Status.PENDING_VERIFICATION
            instance.non_conformity.save(update_fields=["status", "updated_date"])

    @decorators.action(detail=True, methods=["post"])
    def verify_effectiveness(self, request, pk=None):
        action = self.get_object()
        serializer = EffectivenessVerificationSerializer(
            data={**request.data, "action": action.pk, "verified_by": request.user.pk}
        )
        serializer.is_valid(raise_exception=True)
        instance = serializer.save(verified_by=request.user)
        return response.Response(
            EffectivenessVerificationSerializer(instance).data,
            status=status.HTTP_201_CREATED,
        )

    @decorators.action(detail=True, methods=["get"])
    def rescheduling_history(self, request, pk=None):
        return response.Response(
            DueDateChangeSerializer(self.get_object().due_date_changes.all(), many=True).data
        )


class EffectivenessVerificationViewSet(viewsets.ModelViewSet):
    queryset = EffectivenessVerification.objects.all()
    serializer_class = EffectivenessVerificationSerializer


class QualityKPIViewSet(viewsets.ViewSet):
    @decorators.action(detail=False, methods=["get"])
    def summary(self, request):
        today = timezone.localdate()
        start = request.query_params.get("from", today.replace(day=1))
        end = request.query_params.get("to", today)
        findings = NonConformity.objects.filter(detected_date__range=(start, end))
        nc = findings.filter(finding_types__code=FindingType.Code.NON_CONFORMITY).distinct()
        open_nc = nc.exclude(status=NonConformity.Status.CLOSED)
        actions = CorrectiveAction.objects.filter(non_conformity__in=findings)
        implemented = actions.filter(status=CorrectiveAction.Status.IMPLEMENTED)
        evaluated = EffectivenessVerification.objects.filter(action__in=actions)
        on_time = implemented.filter(implemented_at__date__lte=F("due_date")).count()
        total_evaluated = evaluated.count()
        effective = evaluated.filter(result=EffectivenessVerification.Result.EFFECTIVE).count()
        recurrent = nc.filter(recurrence_of__isnull=False).count()
        return response.Response({
            "period": {"from": start, "to": end},
            "overdue_non_conformities": open_nc.filter(
                actions__due_date__lt=today
            ).distinct().count(),
            "action_on_time_percentage": round(on_time / implemented.count() * 100, 2)
            if implemented.exists() else None,
            "open_non_conformity_age": {
                "over_30_days": sum(item.age_days >= 30 for item in open_nc),
                "over_60_days": sum(item.age_days >= 60 for item in open_nc),
            },
            "effectiveness_percentage": round(effective / total_evaluated * 100, 2)
            if total_evaluated else None,
            "recurrence_percentage": round(recurrent / nc.count() * 100, 2)
            if nc.exists() else None,
        })
