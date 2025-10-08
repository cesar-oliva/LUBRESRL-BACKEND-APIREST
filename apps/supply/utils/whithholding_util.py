


class WithholdingUtils:
    def __init__(self, non_taxable_minimum: float = 0):
        self.non_taxable_minimum = non_taxable_minimum

    # ------------------------------
    # Static methods (no state)
    # ------------------------------

    @staticmethod
    def calculate_iibb_withholding(base_amount: float, rate: float) -> float:
        """Calculate IIBB withholding amount."""
        return round(base_amount * rate / 100, 2)

    @staticmethod
    def calculate_income_tax_withholding(amount: float, rate: float, non_taxable_minimum: float = 0, accumulated: float = 0) -> float:
        taxable_base = max(0, amount + accumulated - non_taxable_minimum)
        return round(taxable_base * rate / 100, 2)

    @staticmethod
    def calculate_net_amount(base_amount: float, withholding: float) -> float:
        return round(base_amount - withholding, 2)

    # ------------------------------
    # Instance methods (with state)
    # ------------------------------

    def calculate_with_state(self, amount: float, rate: float, accumulated: float = 0) -> float:
        taxable_base = max(0, amount + accumulated - self.non_taxable_minimum)
        return round(taxable_base * rate / 100, 2)