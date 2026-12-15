from django.test import TestCase
from django.contrib.auth.models import User


class AuthenticationFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='abhi',
            password='SecurePass123!',
        )

    def test_login_page_is_available(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'accounts/login.html')

    def test_dashboard_redirects_anonymous_user_to_login(self):
        response = self.client.get('/dashboard/')

        self.assertRedirects(response, '/?next=/dashboard/')

    def test_valid_login_opens_dashboard(self):
        response = self.client.post(
            '/',
            {'username': 'abhi', 'password': 'SecurePass123!'},
        )

        self.assertRedirects(response, '/dashboard/')
        self.assertContains(self.client.get('/dashboard/'), 'abhi')

    def test_invalid_login_shows_error(self):
        response = self.client.post(
            '/',
            {'username': 'abhi', 'password': 'incorrect'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'सही यूज़रनेम और पासवर्ड दर्ज करें।')

    def test_logout_ends_session(self):
        self.client.force_login(self.user)

        response = self.client.post('/logout/')

        self.assertRedirects(response, '/')
        self.assertRedirects(self.client.get('/dashboard/'), '/?next=/dashboard/')
