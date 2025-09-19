from behave_django.testcase import BehaviorDrivenTestCase


class CustomBehaviorDrivenTestCase(BehaviorDrivenTestCase):
    databases = "__all__"

    @classmethod
    def setUpClass(cls):
        print("✅ CustomBehaviorDrivenTestCase ACTIVADO")
        super().setUpClass()


# pasos para las pruebas unitarias
# 1- arrange
# 2- act
# 3- assert