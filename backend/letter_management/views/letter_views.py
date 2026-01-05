from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from letter_management.models import Letter, letterSettings
from letter_management.serializers import (
    LetterSerializer,
    LetterCreateSerializer,
    LetterUpdateSerializer,
    LetterListSerializer,
    LetterSettingsSerializer
)


class LetterViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Letter CRUD operations

    Endpoints:
    - GET /letters/ - List all letters
    - POST /letters/ - Create a new letter
    - GET /letters/{id}/ - Retrieve a specific letter
    - PUT /letters/{id}/ - Update a letter (full update)
    - PATCH /letters/{id}/ - Update a letter (partial update)
    - DELETE /letters/{id}/ - Delete a letter
    - GET /letters/by_client/{client_id}/ - Get all letters for a specific client
    """
    queryset = Letter.objects.all().select_related('client')
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['client', 'review_status', 'is_first', 'created_by']
    search_fields = ['title', 'letter_id', 'content']
    ordering_fields = ['created_at', 'updated_at', 'title']
    ordering = ['-created_at']

    def get_serializer_class(self):
        """
        Return appropriate serializer based on action
        """
        if self.action == 'list':
            return LetterListSerializer
        elif self.action == 'create':
            return LetterCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return LetterUpdateSerializer
        return LetterSerializer

    def list(self, request, *args, **kwargs):
        """
        List all letters with pagination
        """
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'success': True,
            'count': len(serializer.data),
            'data': serializer.data
        })

    def create(self, request, *args, **kwargs):
        """
        Create a new letter
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        # Return full letter details
        letter = Letter.objects.get(pk=serializer.instance.pk)
        response_serializer = LetterSerializer(letter)

        return Response({
            'success': True,
            'message': 'Letter created successfully',
            'data': response_serializer.data
        }, status=status.HTTP_201_CREATED)

    def retrieve(self, request, *args, **kwargs):
        """
        Retrieve a specific letter by ID
        """
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            'success': True,
            'data': serializer.data
        })

    def update(self, request, *args, **kwargs):
        """
        Full update of a letter
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        # Return full letter details
        response_serializer = LetterSerializer(instance)

        return Response({
            'success': True,
            'message': 'Letter updated successfully',
            'data': response_serializer.data
        })

    def partial_update(self, request, *args, **kwargs):
        """
        Partial update of a letter
        """
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        """
        Delete a letter
        """
        instance = self.get_object()
        letter_id = instance.letter_id
        self.perform_destroy(instance)

        return Response({
            'success': True,
            'message': f'Letter {letter_id} deleted successfully'
        }, status=status.HTTP_204_NO_CONTENT)

    @action(detail=False, methods=['get'], url_path='by_client/(?P<client_id>[^/.]+)')
    def by_client(self, request, client_id=None):
        """
        Get all letters for a specific client
        URL: /letters/by_client/{client_id}/
        """
        letters = self.queryset.filter(client_id=client_id)
        serializer = LetterListSerializer(letters, many=True)

        return Response({
            'success': True,
            'count': len(serializer.data),
            'client_id': client_id,
            'data': serializer.data
        })

    @action(detail=False, methods=['get'], url_path='by_status/(?P<review_status>[^/.]+)')
    def by_status(self, request, review_status=None):
        """
        Get all letters by review status
        URL: /letters/by_status/{review_status}/
        """
        letters = self.queryset.filter(review_status=review_status)
        serializer = LetterListSerializer(letters, many=True)

        return Response({
            'success': True,
            'count': len(serializer.data),
            'status': review_status,
            'data': serializer.data
        })


class LetterSettingsViewSet(viewsets.ModelViewSet):
    """
    ViewSet for LetterSettings CRUD operations

    Endpoints:
    - GET /letter-settings/ - List all letter settings
    - POST /letter-settings/ - Create new letter settings
    - GET /letter-settings/{id}/ - Retrieve specific letter settings
    - PUT /letter-settings/{id}/ - Update letter settings (full update)
    - PATCH /letter-settings/{id}/ - Update letter settings (partial update)
    - DELETE /letter-settings/{id}/ - Delete letter settings
    - GET /letter-settings/by_client/{client_id}/ - Get settings for a specific client
    """
    queryset = letterSettings.objects.all().select_related('client')
    serializer_class = LetterSettingsSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['client']

    def list(self, request, *args, **kwargs):
        """
        List all letter settings
        """
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)

        return Response({
            'success': True,
            'count': len(serializer.data),
            'data': serializer.data
        })

    def create(self, request, *args, **kwargs):
        """
        Create new letter settings
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        return Response({
            'success': True,
            'message': 'Letter settings created successfully',
            'data': serializer.data
        }, status=status.HTTP_201_CREATED)

    def retrieve(self, request, *args, **kwargs):
        """
        Retrieve specific letter settings by ID
        """
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return Response({
            'success': True,
            'data': serializer.data
        })

    def update(self, request, *args, **kwargs):
        """
        Full update of letter settings
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        return Response({
            'success': True,
            'message': 'Letter settings updated successfully',
            'data': serializer.data
        })

    def partial_update(self, request, *args, **kwargs):
        """
        Partial update of letter settings
        """
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        """
        Delete letter settings
        """
        instance = self.get_object()
        self.perform_destroy(instance)

        return Response({
            'success': True,
            'message': 'Letter settings deleted successfully'
        }, status=status.HTTP_204_NO_CONTENT)

    @action(detail=False, methods=['get'], url_path='by_client/(?P<client_id>[^/.]+)')
    def by_client(self, request, client_id=None):
        """
        Get letter settings for a specific client
        URL: /letter-settings/by_client/{client_id}/
        """
        try:
            settings = self.queryset.get(client_id=client_id)
            serializer = self.get_serializer(settings)

            return Response({
                'success': True,
                'data': serializer.data
            })
        except letterSettings.DoesNotExist:
            return Response({
                'success': False,
                'message': f'No settings found for client {client_id}'
            }, status=status.HTTP_404_NOT_FOUND)
