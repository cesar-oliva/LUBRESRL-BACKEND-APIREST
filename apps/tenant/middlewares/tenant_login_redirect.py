""" from django.shortcuts import redirect
from django.urls import reverse

class TenantLoginRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        if response.status_code == 302:
            location = response.get('Location', '')
            login_url = reverse('admin:login')
            # Si la redirección es al login sin tenant, añadir tenant correctamente
            if location.startswith(login_url):
                tenant = getattr(request, 'tenant', None) or request.path.strip('/').split('/')[0]
                # Evitar re-redirigir si ya está en la URL correcta
                expected_url = f'/{tenant}/admin/login/'
                if not location.startswith(expected_url):
                    next_param = request.GET.get('next', request.path)
                    new_location = f'{expected_url}?next={next_param}'
                    return redirect(new_location)

        return response """