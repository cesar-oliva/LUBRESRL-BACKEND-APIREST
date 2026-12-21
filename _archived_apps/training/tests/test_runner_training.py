from behave_django.testcase import BehaviorDrivenTestCase


class CustomBehaviorDrivenTestCase(BehaviorDrivenTestCase):
    databases = ["default", "intrasrl", "lubresrl"]

    @classmethod
    def setUpClass(cls):
        print("✅ CustomBehaviorDrivenTestCase ACTIVADO")
        super().setUpClass()
