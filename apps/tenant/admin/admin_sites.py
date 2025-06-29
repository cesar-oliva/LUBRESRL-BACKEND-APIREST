from django.contrib.admin import AdminSite
from apps.tenant.utils.tenant_context_util import getCurrentTenant
from django.urls import path
from django.urls import reverse
from django.utils.functional import cached_property
from django.urls import reverse as django_reverse


class TenantAdminSite(AdminSite):
    def each_context(self, request):
        context = super().each_context(request)
        tenant = getCurrentTenant()
        context['site_header'] = f"Admin de {tenant}"
        context['site_title'] = f"{tenant.upper()} Admin"
        context['index_title'] = f"Panel de administración para {tenant}"
        return context
    
    def reverse(self, viewname, urlconf=None, args=None, kwargs=None, current_app=None):
        if kwargs is None:
            kwargs = {}
        if 'tenant' not in kwargs:
            tenant = getCurrentTenant()
            if tenant:
                kwargs['tenant'] = tenant
        return django_reverse(viewname, urlconf=urlconf, args=args, kwargs=kwargs, current_app=current_app)

    @cached_property
    def urls(self):
        base_urls, app_name, namespace = super().urls

        extra_urls = [
            path('login/', self.login, name='login'),
            path('logout/', self.logout, name='logout'),
            path('password_change/', self.password_change, name='password_change'),
            path('password_change/done/', self.password_change_done, name='password_change_done'),
        ]

        return extra_urls + base_urls, app_name, namespace

tenant_admin_site = TenantAdminSite(name='tenant_admin')  

