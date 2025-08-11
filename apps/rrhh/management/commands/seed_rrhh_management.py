from django.core.management.base import BaseCommand
from apps.rrhh.models.employee_model import Employee
from apps.rrhh.models.social_security_model import SocialSecurity


class Command(BaseCommand):
    help = "Cargar datos de semilla al iniciar el servidor"

    def handle(self, *args, **kwargs):
        social_security, created = SocialSecurity.objects.get_or_create(
            code="12345",
            defaults={
                "description": "Obra Social de personal Naval",
                "acronym": "OSPN",
                "phone": "381265645",
                "email": "example@gmail.com",
            },
        )
        if created:
            self.stdout.write(
                self.style.SUCCESS(
                    "¡Datos de SocialSecurity cargados con éxito!"
                )
            )
        else:
            self.stdout.write(
                self.style.WARNING("El registro de SocialSecurity ya existe.")
            )

        # Crear o actualizar Employee
        employee, created = Employee.objects.get_or_create(
            dni="28479584",
            defaults={
                "birth_date": "1981-02-01",
                "last_name": "Oliva",
                "first_name": "César Oscar",
                "gender_id": 2,
                "phone": "3814192479",
                "email": "cesar@gmail.com",
                "social_security": social_security,
            },
        )
        if created:
            self.stdout.write(
                self.style.SUCCESS("¡Datos de Employee cargados con éxito!")
            )
        else:
            self.stdout.write(
                self.style.WARNING("El registro de Employee ya existe.")
            )
