from rest_framework import serializers
from apps.supply.models.payment_model import Payment

class PaymentSerializer(serializers.ModelSerializer):
    document_type = serializers.IntegerField(write_only=True)
    receipt_type = serializers.IntegerField(write_only=True)
    letter_type = serializers.CharField(write_only=True)
    place_of_issue = serializers.IntegerField(write_only=True)
    number_receipt = serializers.IntegerField(write_only=True)

    class Meta:
        model = Payment
        fields = [
            'id', 'supplier', 'issue_date', 'voucher_number', 'amount',
            'payment_method', 'document_type', 'receipt_type',
            'letter_type', 'place_of_issue', 'number_receipt',
        ]
        depth = 3

    def create(self, validated_data):
        # Extraer campos adicionales
        doc_type = validated_data.pop('document_type')
        receipt_type = validated_data.pop('receipt_type')
        letter_type = validated_data.pop('letter_type')
        place_of_issue = validated_data.pop('place_of_issue')
        number_receipt = validated_data.pop('number_receipt')

        # Crear el pago
        payment = Payment.objects.create(**validated_data)

        # Generar retención
        payment.generate_withholdings(
            document_type=doc_type,
            receipt_type=receipt_type,
            letter_type=letter_type,
            place_of_issue=place_of_issue,
            number_receipt=number_receipt,
        )

        return payment
