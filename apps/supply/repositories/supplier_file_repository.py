import logging
from apps.supply.models.supplier_file_model import SupplierFile
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository

logger = logging.getLogger(__name__)


class SupplierFileRepository(DjangoRepository[SupplierFile]):

    def __init__(self):
        super().__init__(SupplierFile)