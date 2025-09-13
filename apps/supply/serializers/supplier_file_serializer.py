from rest_framework import serializers
from apps.supply.models.supplier_file_model import SupplierFile

class SupplierFileSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierFile
        fields = ("id", "file", "uploaded_at", "processed", "processing_log")
        read_only_fields = ("uploaded_at", "processed", "processing_log")