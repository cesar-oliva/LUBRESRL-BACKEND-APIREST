from apps.common.abstracts.repository_django_base_abstract import DjangoRepository
from apps.supply.models.payment_model import Payment


class PaymentRepository(DjangoRepository):
    def __init__(self):
        super().__init__(Payment)