from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .forms import UserRegistrationForm
from .models import Profile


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


class ProfileModelTests(TestCase):
    def test_profile_is_created_with_user(self):
        user = get_user_model().objects.create_user(
            username='profileuser',
            password='StrongPass123!',
        )

        self.assertTrue(Profile.objects.filter(user=user).exists())
        self.assertEqual(user.profile, Profile.objects.get(user=user))
