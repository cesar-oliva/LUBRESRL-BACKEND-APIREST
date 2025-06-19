from django.utils.safestring import mark_safe
import os


class ImagePreview:
    
    @staticmethod
    def get_image_preview(image):
        base_url = os.getenv("BASE_URL", "")
        if image and hasattr(image, 'url'):
            return mark_safe(f'<img src="{base_url}{image.url}" width="50" height="50" />')
        return "No Image"