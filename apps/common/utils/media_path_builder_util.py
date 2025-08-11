import uuid
import os
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class MediaPathBuilder:

    def __init__(
        self, base_folder="media", app_name="default", allowed_extensions=None
    ):
        self.base_folder = base_folder  # 'images' o 'documents'
        self.app_name = app_name  # 'rrhh', 'sma', etc.
        self.allowed_extensions = allowed_extensions or []

    def __call__(self, instance, file_name):
        tenant = getCurrentTenant()
        ext = file_name.split(".")[-1].lower()

        if self.allowed_extensions and ext not in self.allowed_extensions:
            raise ValueError(
                f"Extensión '{ext}' no permitida. Solo se permiten: {
                    self.allowed_extensions}"
            )

        unique_name = f"{uuid.uuid4()}.{ext}"
        return os.path.join(
            f"{self.base_folder}/{tenant}/{self.app_name}", unique_name
        )

    def deconstruct(self):
        return (
            f"{self.__module__}.{self.__class__.__name__}",
            [self.base_folder, self.app_name, self.allowed_extensions],
            {},
        )
