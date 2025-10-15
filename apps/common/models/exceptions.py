from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        code = response.status_code
        data = response.data

        message = data.get("detail") or "Ha ocurrido un error."
        details = data if isinstance(data, dict) else {"error": str(data)}

        return Response(
            {
                "code": code,
                "message": message,
                "details": details,
            },
            status=code,
        )

    # Errores no controlados
    return Response(
        {"code": 500, "message": "Error interno del servidor", "details": str(exc)},
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
