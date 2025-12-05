from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from authors.models import Author


class CreateAuthorViewTest(TestCase):
    """Test the create author API endpoint."""

    def setUp(self):
        """Set up test fixtures."""
        self.client = APIClient()
        self.url = reverse('authors:create-author')

    def test_create_author_success(self):
        """Test successfully creating an author via API."""
        data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john.doe@example.com',
            'bio': 'A great author'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['first_name'], 'John')
        self.assertEqual(response.data['last_name'], 'Doe')
        self.assertEqual(response.data['email'], 'john.doe@example.com')
        self.assertEqual(response.data['bio'], 'A great author')
        self.assertEqual(response.data['full_name'], 'John Doe')

        # Verify author is in database
        self.assertTrue(Author.objects.filter(email='john.doe@example.com').exists())

    def test_create_author_without_bio(self):
        """Test creating an author without a bio."""
        data = {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'email': 'jane.smith@example.com'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['bio'], '')

    def test_create_author_missing_required_fields(self):
        """Test validation error when required fields are missing."""
        data = {}
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_name', response.data)
        self.assertIn('last_name', response.data)
        self.assertIn('email', response.data)

    def test_create_author_invalid_email(self):
        """Test validation error for invalid email format."""
        data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'invalid-email'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)

    def test_create_author_duplicate_email(self):
        """Test validation error when email already exists."""
        # Create first author
        Author.objects.create(
            first_name='John',
            last_name='Doe',
            email='john.doe@example.com'
        )

        # Try to create second author with same email
        data = {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'email': 'john.doe@example.com'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)

    def test_create_author_response_includes_all_fields(self):
        """Test that response includes all expected fields."""
        data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john.doe@example.com'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('id', response.data)
        self.assertIn('first_name', response.data)
        self.assertIn('last_name', response.data)
        self.assertIn('email', response.data)
        self.assertIn('bio', response.data)
        self.assertIn('full_name', response.data)
        self.assertIn('created_at', response.data)
        self.assertIn('updated_at', response.data)
