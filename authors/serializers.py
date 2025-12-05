from rest_framework import serializers
from .models import Author


class AuthorSerializer(serializers.ModelSerializer):
    """Serializer for Author model."""

    full_name = serializers.ReadOnlyField()

    class Meta:
        model = Author
        fields = ['id', 'first_name', 'last_name', 'email', 'bio', 'full_name', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class CreateAuthorSerializer(serializers.Serializer):
    """Serializer for creating an author."""

    first_name = serializers.CharField(max_length=100)
    last_name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    bio = serializers.CharField(required=False, allow_blank=True, default='')

    def validate_email(self, value):
        """Validate that the email is unique."""
        if Author.objects.filter(email=value).exists():
            raise serializers.ValidationError("An author with this email already exists.")
        return value
