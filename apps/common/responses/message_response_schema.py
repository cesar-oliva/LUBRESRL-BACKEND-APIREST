from drf_spectacular.utils import inline_serializer
from rest_framework import serializers


def message_response_schema(serializer):
    return inline_serializer(
        name="MessageResponse",
        fields={
            "success": serializers.BooleanField(),
            "message": serializers.CharField(),
            "data": serializer,
        }
    )