from django.test import TestCase
from authors.models import Author


class AuthorModelTest(TestCase):
    """Test the Author model."""

    def test_create_author(self):
        """Test creating an author."""
        author = Author.objects.create(
            first_name='John',
            last_name='Doe',
            email='john.doe@example.com',
            bio='Test bio'
        )
        self.assertEqual(author.first_name, 'John')
        self.assertEqual(author.last_name, 'Doe')
        self.assertEqual(author.email, 'john.doe@example.com')
        self.assertEqual(author.bio, 'Test bio')

    def test_author_str(self):
        """Test the string representation of an author."""
        author = Author.objects.create(
            first_name='Jane',
            last_name='Smith',
            email='jane.smith@example.com'
        )
        self.assertEqual(str(author), 'Jane Smith')

    def test_author_full_name(self):
        """Test the full_name property."""
        author = Author.objects.create(
            first_name='John',
            last_name='Doe',
            email='john.doe@example.com'
        )
        self.assertEqual(author.full_name, 'John Doe')

    def test_email_unique(self):
        """Test that email must be unique."""
        Author.objects.create(
            first_name='John',
            last_name='Doe',
            email='john.doe@example.com'
        )
        with self.assertRaises(Exception):
            Author.objects.create(
                first_name='Jane',
                last_name='Smith',
                email='john.doe@example.com'
            )
