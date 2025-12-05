from django.test import TestCase
from authors.models import Author
from authors.usecases import CreateAuthorUsecase
from authors.usecases.base import ValidationError


class CreateAuthorUsecaseTest(TestCase):
    """Test the CreateAuthorUsecase."""

    def setUp(self):
        """Set up test fixtures."""
        self.usecase = CreateAuthorUsecase()

    def test_create_author_success(self):
        """Test successfully creating an author."""
        data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john.doe@example.com',
            'bio': 'A great author'
        }
        author = self.usecase.execute(data)

        self.assertIsNotNone(author)
        self.assertEqual(author.first_name, 'John')
        self.assertEqual(author.last_name, 'Doe')
        self.assertEqual(author.email, 'john.doe@example.com')
        self.assertEqual(author.bio, 'A great author')

        # Verify author is in database
        self.assertTrue(Author.objects.filter(email='john.doe@example.com').exists())

    def test_create_author_without_bio(self):
        """Test creating an author without a bio."""
        data = {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'email': 'jane.smith@example.com'
        }
        author = self.usecase.execute(data)

        self.assertEqual(author.bio, '')

    def test_create_author_missing_first_name(self):
        """Test validation error when first_name is missing."""
        data = {
            'last_name': 'Doe',
            'email': 'john.doe@example.com'
        }
        with self.assertRaises(ValidationError) as context:
            self.usecase.execute(data)

        self.assertIn('first_name', context.exception.errors)

    def test_create_author_missing_last_name(self):
        """Test validation error when last_name is missing."""
        data = {
            'first_name': 'John',
            'email': 'john.doe@example.com'
        }
        with self.assertRaises(ValidationError) as context:
            self.usecase.execute(data)

        self.assertIn('last_name', context.exception.errors)

    def test_create_author_missing_email(self):
        """Test validation error when email is missing."""
        data = {
            'first_name': 'John',
            'last_name': 'Doe'
        }
        with self.assertRaises(ValidationError) as context:
            self.usecase.execute(data)

        self.assertIn('email', context.exception.errors)

    def test_create_author_invalid_email(self):
        """Test validation error for invalid email format."""
        data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'invalid-email'
        }
        with self.assertRaises(ValidationError) as context:
            self.usecase.execute(data)

        self.assertIn('email', context.exception.errors)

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
        with self.assertRaises(ValidationError) as context:
            self.usecase.execute(data)

        self.assertIn('email', context.exception.errors)

    def test_create_author_first_name_too_long(self):
        """Test validation error when first_name exceeds max length."""
        data = {
            'first_name': 'a' * 101,  # Exceeds 100 character limit
            'last_name': 'Doe',
            'email': 'john.doe@example.com'
        }
        with self.assertRaises(ValidationError) as context:
            self.usecase.execute(data)

        self.assertIn('first_name', context.exception.errors)

    def test_create_author_last_name_too_long(self):
        """Test validation error when last_name exceeds max length."""
        data = {
            'first_name': 'John',
            'last_name': 'a' * 101,  # Exceeds 100 character limit
            'email': 'john.doe@example.com'
        }
        with self.assertRaises(ValidationError) as context:
            self.usecase.execute(data)

        self.assertIn('last_name', context.exception.errors)

    def test_create_author_empty_strings(self):
        """Test validation error when required fields are empty strings."""
        data = {
            'first_name': '',
            'last_name': '',
            'email': ''
        }
        with self.assertRaises(ValidationError) as context:
            self.usecase.execute(data)

        errors = context.exception.errors
        self.assertIn('first_name', errors)
        self.assertIn('last_name', errors)
        self.assertIn('email', errors)
