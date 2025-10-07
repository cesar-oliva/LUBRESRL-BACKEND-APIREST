from rest_framework.test import APITestCase
from django.urls import reverse
from apps.common.models import Address
from apps.common.models.town_model import Town
from apps.common.enums.street_type_choice_enum import StreetTypeChoice

class AddressTestCase(APITestCase):

    def setUp(self):
        """Configuración inicial para las pruebas"""
        # Crear una ciudad o localidad (esto es solo un ejemplo)
        self.town = Town.objects.create(name="Ciudad Ejemplo")

    def test_create_address(self):
        """Probar la creación de una dirección"""
        address_data = {
            "town": self.town.id,
            "street_type": StreetTypeChoice.STREET,
            "street": "Calle Falsa",
            "number": "123",
            "floor": "PB",
            "apartment": "A",
            "intersection": "Esquina 5",
            "neighborhood": "Barrio Ejemplo",
            "block": "Bloque 2",
            "lot": "Lote 4",
            "house": "Casa 1",
            "additional_reference": "Cerca del parque",
        }

        # Crear la dirección
        response = self.client.post(reverse('address-list'), address_data, format='json')
        self.assertEqual(response.status_code, 201)  # Verificamos que la creación sea exitosa

        # Verificamos que la dirección fue realmente creada en la base de datos
        self.assertEqual(Address.objects.count(), 1)
        address = Address.objects.first()
        self.assertEqual(address.street, "Calle Falsa")
        self.assertEqual(address.number, "123")
        self.assertEqual(address.raw_address, "Calle, Calle Falsa, N° 123, Piso PB, Dpto A, Manzana Bloque 2, Lote Lote 4, Casa Casa 1, Barrio Barrio Ejemplo, Esq. Esquina 5, Ref: Cerca del parque, Ciudad Ejemplo")
    
    def test_address_str_method(self):
        """Probar el método __str__ del modelo Address"""
        address = Address.objects.create(
            town=self.town,
            street_type=StreetTypeChoice.STREET,
            street="Calle Ejemplo",
            number="456"
        )
        self.assertEqual(str(address), "Calle Ejemplo 456")

