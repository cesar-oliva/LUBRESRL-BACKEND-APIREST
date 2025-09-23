from io import BytesIO
from django.template.loader import get_template
from weasyprint import HTML
import os

def render_to_pdf(template_src, context_dict={}, output_path=None):
    template = get_template(template_src)
    html_string = template.render(context_dict)

    pdf_file = BytesIO()
    HTML(string=html_string).write_pdf(pdf_file)

    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "wb") as f:
            f.write(pdf_file.getvalue())
        return output_path  

    return None  
