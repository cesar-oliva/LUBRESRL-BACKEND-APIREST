    
from django.utils.html import format_html

def pdf_link(file_field):
    if file_field and hasattr(file_field, 'url'):
        return format_html(
            '<a href="{}" target="_blank" title="Ver PDF">'
            '<i class="fa-solid fa-file-pdf" style="color:red; font-size:18px;"></i>'
            '</a>',
            file_field.url
        )
    return "—"
  