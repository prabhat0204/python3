from django.test import TestCase
from django.urls import reverse
from django.core import mail
from .views import ForgotPasswordView
from .serializers import ForgotPasswordSerializer

class ForgotPasswordViewTests(TestCase):
    def setUp(self):
        self.url = reverse('forgot_password')
        self.valid_data = {'email': 'test@example.com'}
        self.invalid_data = {'email': 'invalid-email'}

    def test_get_request_renders_template(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'forgot_password.html')

    def test_post_request_with_invalid_data(self):
        response = self.client.post(self.url, self.invalid_data)
        self.assertEqual(response.status_code, 400)
        self.assertIn('email', response.data)

    def test_post_request_with_valid_data_sends_email(self):
        response = self.client.post(self.url, self.valid_data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('Password reset', mail.outbox[0].subject)

    def test_post_request_sends_password_reset_link(self):
        self.client.post(self.url, self.valid_data)
        self.assertIn('http://localhost:8000/reset_password/', mail.outbox[0].body)

    def test_forgot_password_serializer_validation(self):
        serializer = ForgotPasswordSerializer(data=self.invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('email', serializer.errors)

    def test_forgot_password_serializer_valid_data(self):
        serializer = ForgotPasswordSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())