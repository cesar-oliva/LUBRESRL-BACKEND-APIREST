from apps.sma.models.requirement_evaluation_model import RequirementEvaluation
from apps.sma.repositories.requirement_evaluation_repository import RequirementEvaluationRepository


class RequirementEvaluationService:
    
    @staticmethod
    def get_all_evaluations():
        return RequirementEvaluation.objects.filter(is_active=True).order_by('-creation_date')

    @staticmethod
    def create_evaluation(data: dict) -> RequirementEvaluation:
        evaluation = RequirementEvaluation.objects.create(**data)
        return evaluation

    @staticmethod
    def update_evaluation(evaluation_id: int, data: dict) -> RequirementEvaluation:
        evaluation = RequirementEvaluationRepository.get_by_id(evaluation_id)
        if not evaluation:
            raise ValueError("Evaluation not found")
        for key, value in data.items():
            setattr(evaluation, key, value)
        evaluation.save()
        return evaluation

    @staticmethod
    def deactivate_evaluation(evaluation_id: int):
        evaluation = RequirementEvaluationRepository.get_by_id(evaluation_id)
        if evaluation:
            evaluation.is_active = False
            evaluation.save()

    @staticmethod
    def get_total_count():
        return RequirementEvaluation.objects.filter(is_active=True).count()

    @staticmethod
    def get_evaluations_by_status(status):
        return RequirementEvaluation.objects.filter(status=status, is_active=True)

    @staticmethod
    def get_evaluations_by_responsible(responsible_id):
        return RequirementEvaluation.objects.filter(responsible_id=responsible_id, is_active=True)

    @staticmethod
    def get_evaluations_between_dates(start_date, end_date):
        return RequirementEvaluation.objects.filter(
            created_date__gte=start_date,
            created_date__lte=end_date,
            is_active=True
        )

    @staticmethod
    def get_count_grouped_by_category():
        from django.db.models import Count
        return RequirementEvaluation.objects.filter(is_active=True) \
            .values('requirement__category__name') \
            .annotate(count=Count('id')) \
            .order_by('-count')
