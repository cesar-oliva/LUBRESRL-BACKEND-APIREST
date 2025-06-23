from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from apps.tenant.utils.tenant_context import get_current_tenant

UserModel = get_user_model()

class TenantAuthBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        tenant_db = get_current_tenant() or 'default'
        try:
            user = UserModel.objects.using(tenant_db).get(username=username)
        except UserModel.DoesNotExist:
            return None
        else:
            if user.check_password(password) and self.user_can_authenticate(user):
                return user
        return None
