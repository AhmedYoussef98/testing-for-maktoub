from django.urls import path, include
from rest_framework.routers import DefaultRouter
from letter_management.views import LetterViewSet, LetterSettingsViewSet

# Create a router and register viewsets
router = DefaultRouter()
router.register(r'letters', LetterViewSet, basename='letter')
router.register(r'letter-settings', LetterSettingsViewSet, basename='letter-settings')

app_name = 'letter_management'

urlpatterns = [
    path('', include(router.urls)),
]
