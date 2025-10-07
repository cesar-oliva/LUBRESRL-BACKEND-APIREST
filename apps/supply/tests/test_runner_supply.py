from behave_django.testcase import BehaviorDrivenTestCase


class CustomBehaviorDrivenTestCase(BehaviorDrivenTestCase):
    databases = "__all__"

    @classmethod
    def setUpClass(cls):
        print("✅ CustomBehaviorDrivenTestCase ACTIVADO")
        super().setUpClass()
