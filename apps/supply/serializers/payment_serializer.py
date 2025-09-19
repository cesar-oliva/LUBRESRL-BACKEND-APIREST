from rest_framework import serializers
from apps.supply.models.payment_model import Payment

class PaymentSerializer(serializers.ModelSerializer):
    document_type = serializers.IntegerField(write_only=True)
    # receipt_type = serializers.IntegerField(write_only=True)
    letter_type = serializers.CharField(write_only=True)
    place_of_issue = serializers.IntegerField(write_only=True)
    tax_condition = serializers.SerializerMethodField()
    tax_payer = serializers.SerializerMethodField()
    razon_social = serializers.SerializerMethodField()
    document_number = serializers.SerializerMethodField()
    receipt_type = serializers.SerializerMethodField()
    #regimen_code = serializers.SerializerMethodField()

    class Meta:
        model = Payment
        fields = [
            'id', 'document_number','razon_social', 'tax_condition','issue_date', 'voucher_number', 'amount',
            'taxable_base','payment_method', 'document_type', 'tax_payer', 'receipt_type',
            'letter_type', 'place_of_issue', 'is_processed',
        ]
        depth = 0


    def get_tax_condition(self, obj):
        if obj.supplier and obj.supplier.tax_condition is not None:
            return obj.supplier.get_tax_condition_display()
        return None

    def get_razon_social(self, obj):
        if obj.supplier and obj.supplier.name is not None:
            return obj.supplier.name
        return None

    def get_document_number(self, obj):
        if obj.supplier and obj.supplier.document_number:
            return obj.supplier.document_number
        return None
    
    def get_receipt_type(self, obj):
        if obj.receipt_type is not None:
            return obj.get_receipt_type_display()
        return None
    
    def get_tax_payer(self, obj):
        if obj.supplier and obj.supplier.tax_payer:
            return obj.supplier.get_tax_payer_display()
        return None
    
    # def get_regimen_code(self, obj):
    #     if obj.supplier and obj.supplier.regimen_code:
    #         return obj.supplier.regimen_code
    #     return None