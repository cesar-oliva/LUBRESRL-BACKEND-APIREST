from import_export import resources
from apps.supply.models.payment_model import Payment


class PaymentResource(resources.ModelResource):

    class Meta:
        model = Payment

