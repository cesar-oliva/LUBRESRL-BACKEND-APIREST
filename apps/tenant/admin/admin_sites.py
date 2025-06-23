from django.contrib.admin import AdminSite

class TenantAdminSite(AdminSite):
    site_header = "Admin <<tenant_db>>"
    site_title = "<<tenant_db>> Admin"
    index_title = "Panel de Administración <<tenant_db>>"

tenant_admin_site = TenantAdminSite(name='tenant_admin')

