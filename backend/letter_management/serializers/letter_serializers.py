from rest_framework import serializers
from letter_management.models import Letter, letterSettings
from enum.letter import LetterStatus, LetterReviewStatus


class LetterSerializer(serializers.ModelSerializer):
    """
    Full letter serializer with all fields
    """
    client_name = serializers.CharField(source='client.name', read_only=True)

    class Meta:
        model = Letter
        fields = "__all__"
        read_only_fields = ['id', 'created_at', 'updated_at']


class LetterCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating new letters
    """
    class Meta:
        model = Letter
        fields = [
            'client',
            'letter_id',
            'title',
            'content',
            'created_by',
            'review_status',
            'review_comments',
            'reviewer_email',
            'letter_url',
            'is_first'
        ]

    def validate_letter_id(self, value):
        """Ensure letter_id is unique for the client"""
        client = self.initial_data.get('client')
        if Letter.objects.filter(client=client, letter_id=value).exists():
            raise serializers.ValidationError(
                "A letter with this ID already exists for this client."
            )
        return value
    
    def validate_review_status(self, value):
        """Ensure review_status is one of the allowed values"""
        if value not in [status[0] for status in LetterReviewStatus.CHOICES]:
            raise serializers.ValidationError(
                f"review_status must be one of {[status[0] for status in LetterReviewStatus.CHOICES]}."
            )
        return value

    def validate_status(self, value):
        """Ensure status is one of the allowed values"""
        if value not in [status[0] for status in LetterStatus.CHOICES]:
            raise serializers.ValidationError(
                f"status must be one of {[status[0] for status in LetterStatus.CHOICES]}."
            )
        return value



class LetterUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating existing letters
    """
    class Meta:
        model = Letter
        fields = [
            'title',
            'content',
            'review_status',
            'review_comments',
            'reviewer_email',
            'letter_url',
            'is_first'
        ]
    
    def validate_review_status(self, value):
        """Ensure review_status is one of the allowed values"""
        if value not in [status[0] for status in LetterReviewStatus.CHOICES]:
            raise serializers.ValidationError(
                f"review_status must be one of {[status[0] for status in LetterReviewStatus.CHOICES]}."
            )
        return value
    def validate_status(self, value):
        """Ensure status is one of the allowed values"""
        if value not in [status[0] for status in LetterStatus.CHOICES]:
            raise serializers.ValidationError(
                f"status must be one of {[status[0] for status in LetterStatus.CHOICES]}."
            )
        return value


class LetterListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for listing letters
    """
    client_name = serializers.CharField(source='client.name', read_only=True)

    class Meta:
        model = Letter
        fields = [
            'id',
            'letter_id',
            'title',
            'content',
            'client_name',
            'created_at',
            'updated_at',
            'review_status',
            'is_first'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class LetterSettingsSerializer(serializers.ModelSerializer):
    """
    Serializer for letter settings
    """
    client_name = serializers.CharField(source='client.name', read_only=True)

    class Meta:
        model = letterSettings
        fields = [
            'id',
            'client',
            'client_name',
            'client_brief',
            'client_instructions',
            'client_memory'
        ]
        read_only_fields = ['id']

    def validate_client_memory(self, value):
        """Ensure client_memory is a valid JSON object"""
        if value is not None and not isinstance(value, dict):
            raise serializers.ValidationError("client_memory must be a JSON object.")
        return value
