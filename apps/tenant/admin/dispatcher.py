from django.http import HttpResponse
from django.shortcuts import redirect

def tenant_admin_dispatcher(request, tenant_slug, path=''):
    # Aquí colocas tu lógica real para despachar según el tenant y path

    # Ejemplo mínimo: redirigir a la URL correcta con tenant
    if not path:
        # Si es /<tenant_slug>/admin/ sin path, mostrar algo o redirigir
        return HttpResponse(f"Admin root para tenant: {tenant_slug}")

    # Aquí podrías importar y usar el admin site customizado para el tenant
    # o simplemente hacer un redirect a /admin/ si quieres que admin sea global

    # Ejemplo: solo muestro tenant y path para debugging
    return HttpResponse(f"Tenant: {tenant_slug}, admin path: {path}")