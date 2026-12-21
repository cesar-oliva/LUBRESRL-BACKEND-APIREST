from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from apps.supply.enums.receipt_type_choice_enum import ReceiptTypeChoice
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.letter_type_choice_enum import LetterTypeChoice
from apps.supply.enums.tax_code_choice_enum import TaxCodeChoice
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.serializers.supplier_choice_option_serializer import SupplierChoicesSerializer
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen


class SupplierChoicesViewSet(viewsets.ViewSet):
    """
    Devuelve todas las listas de choices necesarias para los selects del frontend.
    """
    permission_classes = [AllowAny]

    def list(self, request):
        data = {
            "receipt_types": [{"id": k, "name": v} for k, v in ReceiptTypeChoice.choices],
            "document_types": [{"id": k, "name": v} for k, v in DocumentTypeChoice.choices],
            "letter_types": [{"id": k, "name": v} for k, v in LetterTypeChoice.choices],
            "tax_codes": [{"id": k, "name": v} for k, v in TaxCodeChoice.choices],
            "tax_conditions": [{"id": k, "name": v} for k, v in TaxConditionChoice.choices],
            "income_tax_regimens": IncomeTaxRegimen.objects.all(),
        }
        serializer = SupplierChoicesSerializer(data)
        return Response(serializer.data)