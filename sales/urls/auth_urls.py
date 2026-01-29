"""
Authentication URLs - Register and Login endpoints
"""
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from sales.views import RegisterView, LoginView

urlpatterns = [
    # User registration
    path('register/', RegisterView.as_view(), name='auth_register'),
    
    # User login (get JWT tokens)
    path('login/', LoginView.as_view(), name='auth_login'),
    
    # Refresh JWT token
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
