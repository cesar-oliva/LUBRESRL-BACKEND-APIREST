from abc import ABCMeta
from abc import ABC, abstractmethod
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class CustomMeta(ABCMeta, type(AbstractAudit)):  # Combina las metaclases
    pass


class AbstractRepository(AbstractAudit, ABC, metaclass=CustomMeta):
    class Meta:
        abstract = True
        app_label = "common"
        verbose_name = "repository"
        verbose_name_plural = "repositories"

    @abstractmethod
    def get_by_id(self, evaluation_id: int):
        pass

    @abstractmethod
    def create(self, data: dict):
        pass

    @abstractmethod
    def update(self, evaluation, data: dict):
        pass

    @abstractmethod
    def deactivate(self, evaluation):
        pass

    @abstractmethod
    def get_all(self) -> list:
        pass

    @abstractmethod
    def get_by_status(self, status):
        pass

    @abstractmethod
    def get_by_responsible(self, responsible_id):
        pass

    @abstractmethod
    def get_between_dates(self, start_date, end_date):
        pass

    @abstractmethod
    def count_grouped_by_category(self):
        pass

    @abstractmethod
    def count_active(self):
        pass
