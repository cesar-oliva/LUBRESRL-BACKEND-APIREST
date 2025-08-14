from abc import ABCMeta
from abc import ABC, abstractmethod
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class CustomMeta(ABCMeta, type(AbstractAudit)):
    pass


class AbstractRepositoryInterface(AbstractAudit, ABC, metaclass=CustomMeta):
    class Meta:
        abstract = True
        app_label = "common"
        verbose_name = "repository"
        verbose_name_plural = "repositories"

    @abstractmethod
    def create(self, entity):
        pass

    @abstractmethod
    def update(self, entity):
        pass

    @abstractmethod
    def deactivate(self, entity):
        pass

    @abstractmethod
    def get_by_id(self, id: int):
        pass

    @abstractmethod
    def get_all(self) -> list:
        pass

    @abstractmethod
    def get_by_status(self, status):
        pass

    @abstractmethod
    def get_between_dates(self, start_date, end_date):
        pass

    @abstractmethod
    def count_active(self):
        pass
