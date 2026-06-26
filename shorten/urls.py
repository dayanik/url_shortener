from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ShortURLViewSet, redirect_to_original


router = DefaultRouter()
router.register(r'urls', ShortURLViewSet, basename='urls')

urlpatterns = [
    path('', include(router.urls)),
    path('<str:code>/', redirect_to_original, name='redirect'),
]
