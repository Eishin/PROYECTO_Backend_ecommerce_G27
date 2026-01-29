from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Configuración de Swagger
schema_view = get_schema_view(
    openapi.Info(
        title="E-Commerce API - Ventas de Computadoras",
        default_version='v1',
        description="""
        API REST para sistema de venta de computadoras.
        
        ## Características:
        - CRUD completo de artículos (computadoras)
        - Autenticación JWT
        - Rutas protegidas
        
        ## Autenticación:
        1. Registrar usuario en `/api/auth/register/`
        2. Obtener tokens en `/api/auth/login/`
        3. Usar el token de acceso en header: `Authorization: Bearer <token>`
        """,
        terms_of_service="https://www.example.com/terms/",
        contact=openapi.Contact(email="contact@ecommerce.local"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # API
    path('api/auth/', include('sales.urls.auth_urls')),
    path('api/', include('sales.urls.article_urls')),
    
    # Swagger/OpenAPI documentation
    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
