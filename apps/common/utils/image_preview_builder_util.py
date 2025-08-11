import os
from django.utils.safestring import mark_safe


class ImagePreviewBuilder:
    def __init__(self, width=50, height=50, alt_text="Preview", base_url=None):
        self.width = width
        self.height = height
        self.alt_text = alt_text
        self.base_url = base_url or os.getenv("BASE_URL", "")

    def __call__(self, image):
        if image and hasattr(image, "url"):
            return mark_safe(
                f'<img src="{
                    self.base_url}{
                    image.url}" '
                f'width="{
                    self.width}" height="{
                    self.height}" alt="{
                        self.alt_text}" />'
            )
        return "No Image"

    def deconstruct(self):
        return (
            f"{self.__module__}.{self.__class__.__name__}",
            [self.width, self.height, self.alt_text, self.base_url],
            {},
        )
