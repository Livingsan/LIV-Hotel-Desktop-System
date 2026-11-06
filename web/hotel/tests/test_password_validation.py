from django.test import TestCase

from hotel.forms import RegistrationForm


class RegistrationPasswordValidationTests(TestCase):
    def test_common_weak_password_is_rejected(self):
        form = RegistrationForm(data={
            "username": "new-guest",
            "email": "new-guest@example.test",
            "password1": "password",
            "password2": "password",
        })
        self.assertFalse(form.is_valid())

    def test_strong_password_is_accepted(self):
        form = RegistrationForm(data={
            "username": "new-guest",
            "email": "new-guest@example.test",
            "password1": "Hotel-Guest_2026!Secure",
            "password2": "Hotel-Guest_2026!Secure",
        })
        self.assertTrue(form.is_valid(), form.errors)
