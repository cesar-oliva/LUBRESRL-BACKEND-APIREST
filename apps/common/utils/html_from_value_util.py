from django.utils.html import format_html

def generate_html_from_value(value, color):
        display_value = "-" if value == 0 else value
        return format_html(
            '<span style="color: {};">{}</span>',
            color,
            display_value,
        )
