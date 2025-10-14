from rest_framework import serializers
from apps.supply.models.payment_model import Payment
from apps.supply.models.supplier_model import Supplier

class PaymentSerializer(serializers.ModelSerializer):
    # Recibimos CUIT como FK
    supplier = serializers.CharField(write_only=True)

    # Campos enviados desde el frontend
    receipt_type = serializers.IntegerField(write_only=True)
    letter_type = serializers.CharField(write_only=True)
    place_of_issue = serializers.IntegerField(write_only=True)

    # Campos calculados / display
    tax_condition = serializers.SerializerMethodField(read_only=True)
    tax_payer = serializers.SerializerMethodField(read_only=True)
    razon_social = serializers.SerializerMethodField(read_only=True)
    document_number = serializers.SerializerMethodField(read_only=True)
    receipt_type = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Payment
        fields = [
            'id',
            'supplier',                
            'document_number', 
            'razon_social',    
            'tax_condition',   
            'issue_date',
            'voucher_number',
            'amount',
            'taxable_base',
            'payment_method',
            'tax_payer',                 
            'receipt_type',    
            'letter_type',
            'place_of_issue',
            'is_processed',
            'is_active',
        ]
        depth = 0

    
    # ------------------------------
    # REPRESENTACIÓN
    # ------------------------------
    
    # ===== Métodos para campos calculados =====
    def get_tax_condition(self, obj):
        if obj.supplier and obj.supplier.tax_condition is not None:
            return obj.supplier.get_tax_condition_display()
        return None

    def get_razon_social(self, obj):
        if obj.supplier and obj.supplier.name:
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

    # ===== Sobrescribir create para convertir CUIT en FK =====
    def create(self, validated_data):
        supplier_cuit = validated_data.pop('supplier')
        supplier = Supplier.objects.get(document_number=supplier_cuit)
        payment = Payment.objects.create(supplier=supplier, **validated_data)
        return payment

    # ===== Sobrescribir update si es necesario =====
    def update(self, instance, validated_data):
        if 'supplier' in validated_data:
            supplier_cuit = validated_data.pop('supplier')
            instance.supplier = Supplier.objects.get(document_number=supplier_cuit)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()
        return instance
