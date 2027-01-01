from django.test import TestCase
from django.urls import reverse

from .forms import UserRegistrationForm


class AccountViewsTests(TestCase):
    def test_login_page_links_to_registration(self):
        response = self.client.get(reverse('login'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse('register'))
        self.assertContains(response, "Don't have an account?")

    def test_registration_page_renders(self):
        response = self.client.get(reverse('register'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'account/register.html')


class UserRegistrationFormTests(TestCase):
    def test_password_mismatch_is_rejected(self):
        form = UserRegistrationForm({
            'username': 'testuser',
            'first_name': 'Test',
            'email': 'test@example.com',
            'password': 'StrongPass123!',
            'password2': 'DifferentPass123!',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('Passwords don\'t match', form.errors['password2'])
