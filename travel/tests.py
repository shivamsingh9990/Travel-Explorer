from django.contrib.auth.models import User
from django.test import TestCase


class AuthenticationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='traveler',
            email='traveler@example.com',
            password='test-password-123',
        )

    def test_login_page_is_available(self):
        response = self.client.get('/login/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'travel/login.html')

    def test_login_by_username(self):
        response = self.client.post('/login/', {
            'username': 'traveler',
            'password': 'test-password-123',
        })
        self.assertRedirects(response, '/')

    def test_login_by_email(self):
        response = self.client.post('/login/', {
            'username': 'TRAVELER@example.com',
            'password': 'test-password-123',
        })
        self.assertRedirects(response, '/')

    def test_registration_shows_success_message_on_login(self):
        response = self.client.post('/register/', {
            'first_name': 'New',
            'last_name': 'Traveler',
            'username': 'newtraveler',
            'email': 'newtraveler@example.com',
            'password1': 'test-password-123',
            'password2': 'test-password-123',
        })
        self.assertRedirects(response, '/login/', fetch_redirect_response=False)

        login_response = self.client.get('/login/')
        self.assertContains(login_response, 'Registration successful! Please log in.')

    def test_logged_in_user_name_replaces_login_and_register(self):
        self.client.login(username='traveler', password='test-password-123')

        response = self.client.get('/')

        self.assertContains(response, 'traveler')
        self.assertContains(response, 'Logout')
        self.assertNotContains(response, 'href="/login/"')
        self.assertNotContains(response, 'href="/register/"')
