from django.test import TestCase
from apps.common.utils.encryption_reverse_util import (
    encrypt_password,
    decrypt_password,
)


class EncryptionUtilTest(TestCase):

    def test_encrypt_and_decrypt_password(self):
        original_password = "MiContraseñaS3creta!"

        # Encriptar
        encrypted = encrypt_password(original_password)
        self.assertNotEqual(
            encrypted,
            original_password,
            "La contraseña encriptada no debería ser igual a la original.",
        )
        self.assertTrue(
            encrypted.startswith("gAAAA"),
            "El texto cifrado con Fernet suele comenzar con 'gAAAA'.",
        )

        # Desencriptar
        decrypted = decrypt_password(encrypted)
        self.assertEqual(
            decrypted,
            original_password,
            "La contraseña desencriptada debería coincidir con la original.",
        )
