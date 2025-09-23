# class WithholdingService:

#     @classmethod
#     def create_withholding(cls, *, withholding_class, payment=None, context=None, withholding_id=None, applied_tax_rate=0, total_tax=0):
#         """
#         Crear retención usando Payment o un contexto completo.
#         """
#         if payment is None and context is None:
#             raise ValueError("Debes pasar payment o context")

#         # Si se pasó contexto, extraer Payment
#         if payment is None:
#             payment = context.get('payment')
#             if payment is None:
#                 raise ValueError("El contexto debe contener 'payment'")

#         withholding = withholding_class.objects.create(
#             payment=payment,
#             withholding_id=withholding_id,
#             applied_tax_rate=applied_tax_rate,
#             total_tax=total_tax
#         )

#         # Guardar contexto si quieres usarlo para generar PDF
#         withholding.context = context or {}
#         return withholding

#     @property
#     def get_withholding_context(self, withholding):
#         """
#         Devuelve el contexto listo para pasar al template de la retención.
#         'withholding' es una instancia de IncomeTaxWithholding o GrossIncomeTaxWithholding.
#         """
#         return {
#             "certificate": {
#                 "number": withholding.original_certificate_number,
#                 "date": self.issue_date.strftime("%d/%m/%Y") if self.issue_date else "",
#             },
#             "agent": {
#                 "name": "LUBRE SRL",
#                 "tax_id": "30-71005185-9",
#                 "address": "RUTA NAC 9 KM 1306 - LOS NOGALES - Tucumán - C.P. 4101",
#                 "clarification": "C.P.N. Verónica Tan Jun",
#                 "position": "Accountant",
#             },
#             "subject": {
#                 "name": self.supplier.name,
#                 "tax_id": self.supplier.document_number,
#                 "address": getattr(self.supplier, "address", ""),
#             },
#             "withholding": {
#                 "tax_name": withholding.__class__.__name__.replace("Withholding", "").replace("Tax", " Tax"),
#                 "regime": "Sale of movable goods and inventory",  # o traer de otro campo si existe
#                 "origin_doc": f"{self.voucher_number} - Payment Order",
#                 "document_amount": f"{getattr(self, 'amount', 0):,.2f}",
#                 "amount": f"{withholding.total_tax:,.2f}",
#                 "impossible": "NO",
#             },
#         }