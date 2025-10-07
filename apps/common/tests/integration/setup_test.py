from rest_framework.test import APItestCase
from django.urls import reverse


class SetUpTest(APItestCase):
    def setUp(self):
        self.gender_url = reverse('gender')
        self.town_url = reverse('town')
        return super().setUp()
        
    def tearDown(self):
        return super().tearDown()
        
    
    