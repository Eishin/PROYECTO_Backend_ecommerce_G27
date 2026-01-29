"""
Article URLs - CRUD endpoints for articles
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from sales.views import ArticleViewSet

# Create router and register viewsets
router = DefaultRouter()
router.register(r'articles', ArticleViewSet, basename='article')

urlpatterns = [
    path('', include(router.urls)),
]
