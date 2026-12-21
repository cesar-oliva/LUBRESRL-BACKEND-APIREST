from apps.abstract.models.repository_base_model import AbstractRepository
from apps.sma.models.requirement_evaluation_model import RequirementEvaluation
from django.db.models import Count


class RequirementEvaluationRepository(AbstractRepository):
    @staticmethod
    def get_by_id(evaluation_id: int):
        return RequirementEvaluation.objects.filter(
            id=evaluation_id, is_active=True
        ).first()

    @staticmethod
    def create(data: dict) -> RequirementEvaluation:
        return RequirementEvaluation.objects.create(**data)

    @staticmethod
    def update(evaluation, data: dict) -> RequirementEvaluation:
        for key, value in data.items():
            setattr(evaluation, key, value)
        evaluation.save()
        return evaluation

    @staticmethod
    def deactivate(evaluation):
        evaluation.is_active = False
        evaluation.save()

    @staticmethod
    def get_all() -> list:
        return RequirementEvaluation.objects.filter(is_active=True).order_by(
            "-creation_date"
        )

    @staticmethod
    def get_by_status(status):
        return RequirementEvaluation.objects.filter(
            status=status, is_active=True
        )

    @staticmethod
    def get_by_responsible(responsible_id):
        return RequirementEvaluation.objects.filter(
            responsible_id=responsible_id, is_active=True
        )

    @staticmethod
    def get_between_dates(start_date, end_date):
        return RequirementEvaluation.objects.filter(
            created_date__gte=start_date,
            created_date__lte=end_date,
            is_active=True,
        )

    @staticmethod
    def count_grouped_by_category():
        return (
            RequirementEvaluation.objects.filter(is_active=True)
            .values("requirement__category__name")
            .annotate(count=Count("id"))
            .order_by("-count")
        )

    @staticmethod
    def count_active():
        return RequirementEvaluation.objects.filter(is_active=True).count()
