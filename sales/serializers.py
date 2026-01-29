from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Article


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        help_text="Contraseña del usuario (mínimo 8 caracteres)"
    )
    password2 = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        help_text="Confirmar contraseña"
    )

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'password2']
        extra_kwargs = {
            'email': {'required': True}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                {"password": "Las contraseñas no coinciden."}
            )
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user


class ArticleSerializer(serializers.ModelSerializer):
    is_in_stock = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Article
        fields = [
            'id',
            'name',
            'description',
            'price',
            'stock',
            'brand',
            'processor',
            'ram',
            'storage',
            'graphics_card',
            'is_active',
            'is_in_stock',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "El precio debe ser mayor que cero."
            )
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "El stock no puede ser negativo."
            )
        return value


class ArticleListSerializer(serializers.ModelSerializer):
    is_in_stock = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Article
        fields = [
            'id',
            'name',
            'brand',
            'price',
            'stock',
            'is_in_stock',
            'is_active'
        ]
