from decimal import Decimal
from django.utils import timezone
from apps.supply.models.payment_model import Withholding
from apps.supply.repositories.withholding_repository import WithholdingRepository


class WithholdingBuilder:
    def __init__(self, repository: WithholdingRepository = None):
        self._repository = repository or WithholdingRepository()

        self._supplier = None
        self._issue_date = timezone.now().date()
        self._receipt_type = None
        self._letter_type = None
        self._place_of_issue = 0
        self._voucher_number = "00000001"
        self._amount = Decimal("0.00")
        self._net_amount = Decimal("0.00")
        self._taxable_base = Decimal("0.00")
        self._payment_method = ""
        self._retentions = []

    # --- Fluent Setters ---

    def with_supplier(self, supplier):
        self._supplier = supplier
        return self

    def with_amount(self, amount):
        self._amount = Decimal(amount)
        return self

    def with_net_amount(self, net_amount):
        self._net_amount = Decimal(net_amount)
        return self

    def with_payment_method(self, method):
        self._payment_method = method
        return self

    def with_retentions(self, retentions):
        """Receives a list of Retention objects"""
        self._retentions = retentions or []
        return self

    def with_voucher_number(self, number):
        self._voucher_number = number
        return self

    def with_receipt_type(self, receipt_type):
        self._receipt_type = receipt_type
        return self

    def with_letter_type(self, letter):
        self._letter_type = letter
        return self

    def with_place_of_issue(self, place):
        self._place_of_issue = place
        return self

    # --- Rules and Calculations ---

    def calculate_taxable_base(self):
        if self._retentions:
            total_ret = sum(r.withheld_amount for r in self._retentions)
            self._taxable_base = self._amount - Decimal(total_ret)
        else:
            self._taxable_base = self._amount
        return self

    def calculate_final_amounts(self):
        if not self._net_amount or self._net_amount == 0:
            total_ret = sum(r.withheld_amount for r in self._retentions)
            self._net_amount = self._amount - Decimal(total_ret)
        return self

    # --- Validation ---

    def validate(self):
        if not self._supplier:
            raise ValueError("Supplier is required to create a Payment.")
        if self._amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if not self._payment_method:
            raise ValueError("Payment method must be specified.")
        return self

    # --- Final Construction ---

    def build(self, persist=True):
        self.validate()

        payment_data = {
            "supplier": self._supplier,
            "issue_date": self._issue_date,
            "receipt_type": self._receipt_type,
            "letter_type": self._letter_type,
            "place_of_issue": self._place_of_issue,
            "voucher_number": self._voucher_number,
            "amount": self._amount,
            "net_amount": self._net_amount,
            "taxable_base": self._taxable_base,
            "payment_method": self._payment_method,
            "is_processed": False,
        }

        if persist:
            # Use repository to create and save
            payment = self._repository.create(**payment_data)
        else:
            # Just return a non-persisted Payment object
            payment = Payment(**payment_data)

        return payment