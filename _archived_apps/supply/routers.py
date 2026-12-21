from . import views
from django.urls import path, include
from rest_framework import routers
from apps.supply.views.supplier_viewset import SupplierViewSet
from apps.supply.views.document_type_viewset import DocumentTypeViewSet
from apps.supply.views.tax_condition_viewset import TaxConditionViewSet
from apps.supply.views.tax_payer_viewset import TaxPayerViewSet
from apps.supply.views.letter_type_viewset import LetterTypeViewSet
from apps.supply.views.receipt_type_viewset import ReceiptTypeViewSet
from apps.supply.views.tax_code_viewset import TaxCodeViewSet
from apps.supply.views.suspended_subjects_viewset import SuspendedSubjectsViewSet
from apps.supply.views.supplier_withholding_viewset import SupplierWithholdingViewSet
from apps.supply.views.payment_viewset import PaymentViewSet
from apps.supply.views.supplier_file_viewset import SupplierFileViewSet
from apps.supply.views.income_tax_regimen_viewset import IncomeTaxRegimenViewSet
from apps.supply.views.supplier_choice_option_viewset import SupplierChoicesViewSet
from apps.supply.views.supplier_file_upload_viewset import SupplierFileUploadViewSet
from apps.supply.views.supplier_file_query_viewset import SupplierFileQueryViewSet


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
router.register(r"tax-regimen", IncomeTaxRegimenViewSet, basename="tax-regimen")
router.register(r"tax-payer", TaxPayerViewSet, basename="tax-payer")
router.register(r'supplier-options', SupplierChoicesViewSet, basename='supplier-choices')
router.register(r"supplier-files", SupplierFileViewSet, basename="supplier-files")
router.register(r'supplier-files-upload', SupplierFileUploadViewSet, basename="supplier-files-upload")
router.register(r'supplier-files-query', SupplierFileQueryViewSet, basename="supplier-files-query")


urlpatterns = [
    path("", include(router.urls)),
]

