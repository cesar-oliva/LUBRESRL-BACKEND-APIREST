# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import AllowAny
# from apps.common.utils.render_to_pdf_util import render_to_pdf
# from datetime import date

# class ReporteRetentionIncomePDFView(APIView):
#     permission_classes = [AllowAny]

#     def get(self, request):
#         context = {
#             "certificate": {"number": "0000-2025-000655", "date": "19/09/2025"},
#             "agent": {
#                 "name": "LUBRE SRL",
#                 "document_number": "30-71005185-9",
#                 "street": "RUTA NAC 9 KM 1306 - LOS NOGALES - Tucumán - C.P. 4101",
#                 "clarification": "C.P.N. Verónica Tan Jun",
#                 "position": "Accountant",
#             },
#             "subject": {
#                 "name": "SINTESIS SRL",
#                 "document_number": "30-60878821-9",
#                 "street": "AV KIRCHNER 3200 - SM DE TUCUMAN - Tucumán - C.P. 4000",
#             },
#             "withholding": {
#                 "tax_name": "Income Tax",
#                 "regime": "Sale of movable goods and inventory",
#                 "origin_doc": "06 - Payment Order No. 000000011426",
#                 "document_amount": "66,632,161.24",
#                 "amount": "1,075,175.34",
#                 "impossible": "NO",
#             },
#         }

#         pdf = render_to_pdf("withholdings/income_certificate.html", context)
#         return pdf