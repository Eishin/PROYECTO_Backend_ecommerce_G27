from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from decimal import Decimal
from .models import Article


class ArticleModelTest(TestCase):
    def setUp(self):
        self.article = Article.objects.create(
            name="Laptop Test",
            description="Test description",
            price=Decimal("999.99"),
            stock=10,
            brand="TestBrand",
            processor="Intel i5",
            ram="8GB",
            storage="256GB SSD"
        )

    def test_article_creation(self):
        self.assertEqual(self.article.name, "Laptop Test")
        self.assertTrue(self.article.is_in_stock())

    def test_reduce_stock(self):
        initial_stock = self.article.stock
        self.article.reduce_stock(5)
        self.assertEqual(self.article.stock, initial_stock - 5)


class ArticleAPITest(TestCase):
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Get JWT token
        response = self.client.post('/api/auth/login/', {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.token = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token}')
        
        self.article_data = {
            'name': 'Test Laptop',
            'description': 'Test description',
            'price': '1299.99',
            'stock': 15,
            'brand': 'Dell',
            'processor': 'Intel i7',
            'ram': '16GB',
            'storage': '512GB SSD',
            'graphics_card': 'NVIDIA GTX 1650'
        }

    def test_create_article(self):
        response = self.client.post('/api/articles/', self.article_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_articles(self):
        response = self.client.get('/api/articles/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_unauthenticated_request(self):
        client = APIClient()  # New client without token
        response = client.get('/api/articles/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
