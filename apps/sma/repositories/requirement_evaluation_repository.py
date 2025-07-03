from apps.sma.models.requirement_evaluation_model import RequirementEvaluation


class RequirementEvaluationRepository:

    @staticmethod
    def get_by_id(evaluation_id: int):
        return RequirementEvaluation.objects.filter(id=evaluation_id).first()

    @staticmethod
    def filter_by_process(process_id: int):
        return RequirementEvaluation.objects.filter(process_area_id=process_id)

    @staticmethod
    def filter_by_status(status: str):
        return RequirementEvaluation.objects.filter(status=status)

    @staticmethod
    def all_active():
        return RequirementEvaluation.objects.filter(is_active=True)