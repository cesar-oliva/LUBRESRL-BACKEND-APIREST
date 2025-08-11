from datetime import datetime
from django.utils.html import format_html


class PersonService:
    @staticmethod
    def calculate_age(birth_date):
        today = datetime.now()
        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1
        return age

    @staticmethod
    def format_age_colored(age):
        if age >= 60:
            return format_html('<span style="color: red;">{0}</span>', age)
        elif age < 30:
            return format_html('<span style="color: green;">{0}</span>', age)
        else:
            return format_html('<span style="color: orange;">{0}</span>', age)
