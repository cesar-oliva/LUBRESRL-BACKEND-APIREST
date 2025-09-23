# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import AllowAny
# from apps.common.utils.render_to_pdf_util import render_to_pdf
# from datetime import date

# class ReporteRetentionGrossPDFView(APIView):
#     permission_classes = [AllowAny]

#     def get(self, request):
#         item = {
#             "date": date.today(),
#             "number": "1234",
#             "number_receipt": "5678",
#             "amount": "100000",
#             "base_calculation": "95000",
#             "total_tax": "4750",
#             "tax": "5",
#             "cuit": {
#                 "name": "Juan Pérez",
#                 "street": "Av. Siempre Viva",
#                 "number": "742",
#             }
#         }

#         context = {
#             "agent": "AGENTE EJEMPLO S.A.",
#             "cuit": "20-12345678-9",
#             "address": "Calle Falsa 123",
#             "iibb": "12345678-9",
#             "item": item
#         }

#         pdf = render_to_pdf("withholdings/gross_certificate.html", context)
#         return pdf