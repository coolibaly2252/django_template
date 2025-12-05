# Django Template Project

A Django project template demonstrating clean architecture with use cases pattern.

## Project Structure

```
django_template/
├── config/                 # Project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── authors/               # Authors application
│   ├── models.py          # Author model
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API views
│   ├── urls.py            # URL routing
│   ├── admin.py           # Admin configuration
│   ├── usecases/          # Business logic layer
│   │   ├── base.py        # Base use case class
│   │   └── create_author.py  # CreateAuthorUsecase
│   └── tests/             # Test suite
│       ├── test_models.py
│       ├── test_usecases.py
│       └── test_views.py
├── manage.py
└── requirements.txt
```

## Features

- Clean architecture with use cases pattern
- Separation of concerns (models, use cases, views)
- Comprehensive test suite
- Django REST Framework integration
- Author management with CRUD operations

## Use Cases

### CreateAuthorUsecase

The `CreateAuthorUsecase` handles the business logic for creating new authors.

**Features:**
- Input validation (required fields, email format, name length)
- Email uniqueness check
- Database transaction handling
- Clear error messages

**Usage:**

```python
from authors.usecases import CreateAuthorUsecase

usecase = CreateAuthorUsecase()
author = usecase.execute({
    'first_name': 'John',
    'last_name': 'Doe',
    'email': 'john.doe@example.com',
    'bio': 'Optional biography'
})
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py migrate
```

3. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

4. Run the development server:
```bash
python manage.py runserver
```

## API Endpoints

### Create Author

**POST** `/api/authors/`

**Request Body:**
```json
{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@example.com",
    "bio": "Optional biography"
}
```

**Response (201 Created):**
```json
{
    "id": 1,
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@example.com",
    "bio": "Optional biography",
    "full_name": "John Doe",
    "created_at": "2025-12-05T10:00:00Z",
    "updated_at": "2025-12-05T10:00:00Z"
}
```

## Running Tests

Run all tests:
```bash
python manage.py test
```

Run specific test file:
```bash
python manage.py test authors.tests.test_usecases
```

Run with coverage:
```bash
coverage run --source='.' manage.py test
coverage report
```

## Architecture

This project follows a clean architecture approach with three main layers:

1. **Domain Layer** (`models.py`): Core business entities
2. **Application Layer** (`usecases/`): Business logic and use cases
3. **Interface Layer** (`views.py`, `serializers.py`): API endpoints and data transformation

This separation ensures:
- Testability: Each layer can be tested independently
- Maintainability: Clear separation of concerns
- Flexibility: Easy to swap implementations
- Scalability: Business logic is independent of frameworks

## License

MIT
