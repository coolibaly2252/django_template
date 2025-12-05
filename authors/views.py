from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import CreateAuthorSerializer, AuthorSerializer
from .usecases import CreateAuthorUsecase
from .usecases.base import ValidationError


@api_view(['POST'])
def create_author(request):
    """
    Create a new author using the CreateAuthorUsecase.

    Request Body:
        {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john.doe@example.com",
            "bio": "Optional biography"
        }

    Returns:
        201: Author created successfully
        400: Validation error
    """
    # Validate input with serializer
    serializer = CreateAuthorSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # Execute the use case
    usecase = CreateAuthorUsecase()
    try:
        author = usecase.execute(serializer.validated_data)

        # Serialize and return the created author
        response_serializer = AuthorSerializer(author)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    except ValidationError as e:
        return Response({'errors': e.errors}, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(
            {'error': 'An unexpected error occurred.', 'detail': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
