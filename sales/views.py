from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Article
from .serializers import ArticleSerializer, ArticleListSerializer, UserSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = UserSerializer

    @swagger_auto_schema(
        operation_description="Registrar un nuevo usuario",
        responses={
            201: openapi.Response(
                description="Usuario creado exitosamente",
                schema=UserSerializer
            ),
            400: "Datos de entrada inválidos"
        }
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class LoginView(generics.GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = UserSerializer

    @swagger_auto_schema(
        operation_description="Iniciar sesión y obtener tokens JWT",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['username', 'password'],
            properties={
                'username': openapi.Schema(
                    type=openapi.TYPE_STRING,
                    description='Nombre de usuario'
                ),
                'password': openapi.Schema(
                    type=openapi.TYPE_STRING,
                    description='Contraseña'
                ),
            },
        ),
        responses={
            200: openapi.Response(
                description="Login exitoso",
                schema=openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    properties={
                        'access': openapi.Schema(
                            type=openapi.TYPE_STRING,
                            description='Token de acceso JWT'
                        ),
                        'refresh': openapi.Schema(
                            type=openapi.TYPE_STRING,
                            description='Token de actualización JWT'
                        ),
                        'user': openapi.Schema(
                            type=openapi.TYPE_OBJECT,
                            properties={
                                'id': openapi.Schema(type=openapi.TYPE_INTEGER),
                                'username': openapi.Schema(type=openapi.TYPE_STRING),
                                'email': openapi.Schema(type=openapi.TYPE_STRING),
                            }
                        ),
                    }
                )
            ),
            400: "Credenciales inválidas"
        }
    )
    def post(self, request, *args, **kwargs):
        from django.contrib.auth import authenticate
        
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response(
                {'error': 'Por favor proporcione username y password'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = authenticate(username=username, password=password)

        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email
                }
            }, status=status.HTTP_200_OK)
        else:
            return Response(
                {'error': 'Credenciales inválidas'},
                status=status.HTTP_400_BAD_REQUEST
            )


class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ArticleListSerializer
        return ArticleSerializer

    @swagger_auto_schema(
        operation_description="Listar todos los artículos disponibles",
        responses={200: ArticleListSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Crear un nuevo artículo",
        responses={
            201: ArticleSerializer,
            400: "Datos inválidos"
        }
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Obtener detalles de un artículo específico",
        responses={
            200: ArticleSerializer,
            404: "Artículo no encontrado"
        }
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Actualizar completamente un artículo",
        responses={
            200: ArticleSerializer,
            400: "Datos inválidos",
            404: "Artículo no encontrado"
        }
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Actualizar parcialmente un artículo",
        responses={
            200: ArticleSerializer,
            400: "Datos inválidos",
            404: "Artículo no encontrado"
        }
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Eliminar un artículo",
        responses={
            204: "Artículo eliminado exitosamente",
            404: "Artículo no encontrado"
        }
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Obtener artículos activos (en stock)",
        responses={200: ArticleListSerializer(many=True)}
    )
    @action(detail=False, methods=['get'])
    def active(self, request):
        active_articles = self.queryset.filter(is_active=True)
        serializer = ArticleListSerializer(active_articles, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Obtener artículos por marca",
        manual_parameters=[
            openapi.Parameter(
                'brand',
                openapi.IN_QUERY,
                description="Nombre de la marca",
                type=openapi.TYPE_STRING,
                required=True
            )
        ],
        responses={200: ArticleListSerializer(many=True)}
    )
    @action(detail=False, methods=['get'])
    def by_brand(self, request):
        brand = request.query_params.get('brand', None)
        if brand:
            articles = self.queryset.filter(brand__icontains=brand)
            serializer = ArticleListSerializer(articles, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Parámetro "brand" es requerido'},
            status=status.HTTP_400_BAD_REQUEST
        )
