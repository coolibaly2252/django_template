from typing import Dict, Any
from django.db import transaction
from ..models import Author
from .base import UseCase, ValidationError


class CreateAuthorUsecase(UseCase):
    """Use case for creating a new author.

    This use case handles the business logic for creating a new author,
    including validation and database operations.
    """

    def execute(self, data: Dict[str, Any]) -> Author:
        """
        Create a new author.

        Args:
            data: Dictionary containing author data with keys:
                - first_name (str): Author's first name
                - last_name (str): Author's last name
                - email (str): Author's email address
                - bio (str, optional): Author's biography

        Returns:
            Author: The created author instance

        Raises:
            ValidationError: If the provided data is invalid
        """
        # Validate required fields
        self._validate_data(data)

        # Check if author with this email already exists
        if Author.objects.filter(email=data['email']).exists():
            raise ValidationError({
                'email': 'An author with this email already exists.'
            })

        # Create the author
        with transaction.atomic():
            author = Author.objects.create(
                first_name=data['first_name'],
                last_name=data['last_name'],
                email=data['email'],
                bio=data.get('bio', '')
            )

        return author

    def _validate_data(self, data: Dict[str, Any]) -> None:
        """
        Validate the input data.

        Args:
            data: Dictionary containing author data

        Raises:
            ValidationError: If required fields are missing or invalid
        """
        errors = {}

        # Check required fields
        required_fields = ['first_name', 'last_name', 'email']
        for field in required_fields:
            if field not in data or not data[field]:
                errors[field] = f'{field.replace("_", " ").title()} is required.'

        # Validate email format (basic validation)
        if 'email' in data and data['email']:
            email = data['email']
            if '@' not in email or '.' not in email.split('@')[-1]:
                errors['email'] = 'Invalid email format.'

        # Validate name lengths
        if 'first_name' in data and data['first_name'] and len(data['first_name']) > 100:
            errors['first_name'] = 'First name must not exceed 100 characters.'

        if 'last_name' in data and data['last_name'] and len(data['last_name']) > 100:
            errors['last_name'] = 'Last name must not exceed 100 characters.'

        if errors:
            raise ValidationError(errors)
