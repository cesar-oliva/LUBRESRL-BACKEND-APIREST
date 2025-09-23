from . import views
from django.urls import path, include
from rest_framework import routers
from apps.supply.views.supplier_view import SupplierViewSet
from apps.supply.views.document_type_view import DocumentTypeViewSet
from apps.supply.views.tax_condition_view import TaxConditionViewSet
from apps.supply.views.letter_type_view import LetterTypeViewSet
from apps.supply.views.receipt_type_view import ReceiptTypeViewSet
from apps.supply.views.tax_code_view import TaxCodeViewSet
from apps.supply.views.suspended_subjects_view import SuspendedSubjectsViewSet
from apps.supply.views.supplier_withholding_view import SupplierWithholdingViewSet
from apps.supply.views.payment_view import PaymentViewSet
from apps.supply.views.supplier_file_upload_view import SupplierFileViewSet
from apps.supply.views.income_tax_regimen_view import IncomeTaxRegimenViewSet
from apps.supply.views.supplier_choice_option_views import SupplierChoicesViewSet


router = routers.DefaultRouter()


router.register(r"suppliers", SupplierViewSet, basename="supplier")
router.register(r"document-types", DocumentTypeViewSet, basename="document-types")
router.register(r"tax-condition", TaxConditionViewSet, basename="tax-condition")
router.register(r"letter-types", LetterTypeViewSet, basename="letter-types")
router.register(r"receipt-types", ReceiptTypeViewSet, basename="receipt-types")
router.register(r"tax-codes", TaxCodeViewSet, basename="tax-codes")
router.register(r"payments", PaymentViewSet, basename="payments")
router.register(r"suspended-subjects", SuspendedSubjectsViewSet, basename="suspended-subjects")
router.register(r"supplier-withholdings", SupplierWithholdingViewSet, basename="supplier-withholdings")
router.register(r"supplier-files", SupplierFileViewSet, basename="supplier-files")
router.register(r"tax-regimen", IncomeTaxRegimenViewSet, basename="tax-regimen")
router.register(r'supplier-options', SupplierChoicesViewSet, basename='supplier-choices')


urlpatterns = [
    path("", include(router.urls)),
]

