from django.shortcuts import redirect
from django.urls import reverse

class TenantLoginRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        
    def __call__(self, request):
        response = self.get_response(request)
        if response.status_code == 302:
            location = response.get('Location', '')
            from django.urls import reverse
            if location.startswith(reverse('admin:login')):
                path_parts = request.path.strip('/').split('/')
                if path_parts:
                    tenant_slug = path_parts[0]
                    new_location = f'/{tenant_slug}/admin/login/?next={request.path}'
                    return redirect(new_location)
        return response