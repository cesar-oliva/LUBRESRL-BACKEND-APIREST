from django.db import models

class ReceiptTypeChoice(models.IntegerChoices):
    INVOICE = 1, "Factura"
    RECEIPT = 2, "Recibo"
    CREDIT_NOTE = 3, "Nota De Crédito"
    DEBIT_NOTE = 4, "Nota De Débito"
    OTHER_DOCUMENT = 5, "Otro Comprobante"
    PAYMENT_ORDER = 6, "Orden De Pago"
    PAYSLIP = 7, "Recibo De Sueldo"
    PAYSLIP_REFUND = 8, "Recibo De Sueldo - Devolución"
    PUBLIC_DEED = 9, "Escritura Pública"
    C_1116 = 10, "C.1116"
    INVOICE_16_DIGITS = 11, "Factura (16 Dígitos)"
    EARNINGS_RECEIPT = 12, "Recibo De Haberes"
    EARNINGS_RECEIPT_REFUND = 13, "Recibo De Haberes - Devolución"
    UTILITY_BILL_A = 17, "Liquidación De Servicios Públicos - Clase A"
    UTILITY_BILL_B = 18, "Liquidación De Servicios Públicos - Clase B"
    UTILITY_BILL_A_NEG = 19, "Liquidación De Servicios Públicos - Clase A - Valor Negativo"
    UTILITY_BILL_B_NEG = 20, "Liquidación De Servicios Públicos - Clase B - Valor Negativo"
    PRIMARY_PURCHASE_A_FISHING = 23, 'Comprobante "A" De Compra Primaria (Pesquero Marítimo)'
    PRIMARY_CONSIGNMENT_A_FISHING = 24, 'Comprobante "A" De Consignación Primaria (Pesquero Marítimo)'
    PRIMARY_PURCHASE_B_FISHING = 25, 'Comprobante "B" De Compra Primaria (Pesquero Marítimo)'
    PRIMARY_CONSIGNMENT_B_FISHING = 26, 'Comprobante "B" De Consignación Primaria (Pesquero Marítimo)'
    OTHER_DOCUMENTS = 99, "Otros Comprobantes"