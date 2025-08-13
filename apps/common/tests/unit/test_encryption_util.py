from django.test import TestCase
from apps.common.utils.encryption_util import (
    encrypt_password,
    is_password_encrypted,
    verify_password,
)


class EncryptionUtilHashTest(TestCase):

    def test_encrypt_password_generates_hash(self):
        raw_password = "S3cretPassword!"
        hashed = encrypt_password(raw_password)

        self.assertNotEqual(
            raw_password,
            hashed,
            "La contraseña encriptada no debe coincidir con la original.",
        )
        self.assertTrue(
            is_password_encrypted(hashed),
            "El hash debería comenzar con 'pbkdf2_'.",
        )

    def test_verify_password_matches(self):
        raw_password = "S3cretPassword!"
        hashed = encrypt_password(raw_password)

        self.assertTrue(
            verify_password(raw_password, hashed),
            "La verificación debe devolver True si la contraseña coincide.",
        )

    def test_verify_password_fails_on_wrong_password(self):
        raw_password = "S3cretPassword!"
        wrong_password = "OtraPassword!"
        hashed = encrypt_password(raw_password)

        self.assertFalse(
            verify_password(wrong_password, hashed),
            "La verificación debe devolver False si la contraseña no coincide.",
        )
