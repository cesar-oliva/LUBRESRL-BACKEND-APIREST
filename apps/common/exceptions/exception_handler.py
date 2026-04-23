from rest_framework.views import exception_handler as drf_exception_handler
from rest_framework.response import Response
from rest_framework import status

from .errors import AppError
from rest_framework.exceptions import ValidationError, NotFound, PermissionDenied

from django.conf import settings
import logging

logger = logging.getLogger(__name__)


# =========================================================
# CONTEXTO BASE UNIFICADO
# =========================================================
def build_context(request):
    return {
        "path": request.path if request else None,
        "method": request.method if request else None,
        "user": str(request.user) if request and request.user else None,
    }


# =========================================================
# CUSTOM EXCEPTION HANDLER
# =========================================================
def custom_exception_handler(exc, context):
    """
    Handler global de excepciones para DRF.
    """

    request = context.get("request")
    base_context = build_context(request)

    # =========================================================
    # 1. ERRORES CONTROLADOS (DOMINIO - AppError)
    # =========================================================
    if isinstance(exc, AppError):

        logger.warning(
            f"AppError: {exc.code}",
            extra={
                "app_message": exc.message,
                "error_code": exc.code,
                "error_details": exc.details,
                **base_context,
            }
        )

        return Response(
            {
                "ok": False,
                "code": exc.code,
                "message": exc.message,
                "details": exc.details,
                "context": exc.context or base_context,
            },
            status=exc.status,
        )

    # =========================================================
    # 2. ERRORES DRF CONOCIDOS
    # =========================================================
    if isinstance(exc, ValidationError):
        return Response(
            {
                "ok": False,
                "code": "validation_error",
                "message": "Error de validación",
                "details": exc.detail,
                "context": base_context,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    if isinstance(exc, NotFound):
        return Response(
            {
                "ok": False,
                "code": "not_found",
                "message": "Recurso no encontrado",
                "details": {},
                "context": base_context,
            },
            status=status.HTTP_404_NOT_FOUND,
        )

    if isinstance(exc, PermissionDenied):
        return Response(
            {
                "ok": False,
                "code": "permission_denied",
                "message": "No tienes permisos para esta acción",
                "details": {},
                "context": base_context,
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    # =========================================================
    # 3. FALLBACK DRF (errores internos del framework)
    # =========================================================
    response = drf_exception_handler(exc, context)

    if response is not None:
        data = response.data

        if isinstance(data, dict):
            message = data.get("detail") or data.get("message") or "Error en la solicitud"
            if isinstance(data, dict):
                message = data.get("detail") or data.get("message") or "Error en la solicitud"
                details = data 

        elif isinstance(data, list):
            message = "Error de validación"
            details = {"errors": data}

        else:
            message = str(data)
            details = {"error": message}

        return Response(
            {
                "ok": False,
                "code": "drf_error",
                "message": message,
                "details": details,
                "context": base_context,
            },
            status=response.status_code,
        )

    # =========================================================
    # 4. ERROR NO CONTROLADO (500)
    # =========================================================
    logger.exception(
        "Unhandled exception occurred",
        exc_info=exc,
        extra={
            **base_context,
        }
    )

    details = {"error": str(exc)} if settings.DEBUG else {}

    return Response(
        {
            "ok": False,
            "code": "server_error",
            "message": "Error interno del servidor",
            "details": details,
            "context": base_context,
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )