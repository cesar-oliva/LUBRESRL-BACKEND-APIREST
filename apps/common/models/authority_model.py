from apps.abstract.models.authority_base_model import AbstractAuthority
        
class Authority(AbstractAuthority):
    class Meta:
        app_label = 'common'
        verbose_name = "Authority"
        verbose_name_plural = "Authorities"