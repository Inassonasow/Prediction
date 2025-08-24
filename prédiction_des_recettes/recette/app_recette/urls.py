from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BudgetPredictionViewSet

router = DefaultRouter()
router.register(r'predictions', BudgetPredictionViewSet, basename='prediction')

urlpatterns = [
    path('', include(router.urls)),  # Toutes les routes du router seront préfixées par 'api/'
]