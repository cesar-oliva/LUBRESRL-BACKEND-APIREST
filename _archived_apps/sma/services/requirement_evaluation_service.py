from apps.sma.repositories.requirement_evaluation_repository import (
    RequirementEvaluationRepository,
)
from apps.sma.models.requirement_evaluation_model import RequirementEvaluation


class RequirementEvaluationService:

    @staticmethod
    def get_all_evaluations():
        return RequirementEvaluationRepository.get_all()

    @staticmethod
    def create_evaluation(data: dict) -> RequirementEvaluation:
        return RequirementEvaluationRepository.create(data)

    @staticmethod
    def update_evaluation(
        evaluation_id: int, data: dict
    ) -> RequirementEvaluation:
        evaluation = RequirementEvaluationRepository.get_by_id(evaluation_id)
        if not evaluation:
            raise ValueError("Evaluation not found")
        return RequirementEvaluationRepository.update(evaluation, data)

    @staticmethod
    def deactivate_evaluation(evaluation_id: int):
        evaluation = RequirementEvaluationRepository.get_by_id(evaluation_id)
        if evaluation:
            RequirementEvaluationRepository.deactivate(evaluation)

    @staticmethod
    def get_total_count():
        return RequirementEvaluationRepository.count_active()

    @staticmethod
    def get_evaluations_by_status(status):
        return RequirementEvaluationRepository.get_by_status(status)

    @staticmethod
    def get_evaluations_by_responsible(responsible_id):
        return RequirementEvaluationRepository.get_by_responsible(
            responsible_id
        )

    @staticmethod
    def get_evaluations_between_dates(start_date, end_date):
        return RequirementEvaluationRepository.get_between_dates(
            start_date, end_date
        )

    @staticmethod
    def get_count_grouped_by_category():
        return RequirementEvaluationRepository.count_grouped_by_category()
