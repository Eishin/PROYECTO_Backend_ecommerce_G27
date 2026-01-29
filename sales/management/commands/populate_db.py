"""
Custom Django management command to populate the database with sample articles
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from sales.models import Article
from decimal import Decimal


class Command(BaseCommand):
    help = 'Populate database with sample computer articles'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creando datos de prueba...')

        # Create sample articles
        articles_data = [
            {
                'name': 'Laptop Dell XPS 15',
                'description': 'Laptop de alto rendimiento con pantalla InfinityEdge de 15.6 pulgadas',
                'price': Decimal('1299.99'),
                'stock': 10,
                'brand': 'Dell',
                'processor': 'Intel Core i7-11800H',
                'ram': '16GB DDR4',
                'storage': '512GB NVMe SSD',
                'graphics_card': 'NVIDIA GeForce RTX 3050 Ti',
            },
            {
                'name': 'HP Pavilion Gaming 15',
                'description': 'Laptop gaming con excelente relación calidad-precio',
                'price': Decimal('899.99'),
                'stock': 15,
                'brand': 'HP',
                'processor': 'AMD Ryzen 5 5600H',
                'ram': '8GB DDR4',
                'storage': '256GB SSD + 1TB HDD',
                'graphics_card': 'NVIDIA GeForce GTX 1650',
            },
            {
                'name': 'Lenovo ThinkPad X1 Carbon',
                'description': 'Ultrabook empresarial ligero y potente',
                'price': Decimal('1499.99'),
                'stock': 8,
                'brand': 'Lenovo',
                'processor': 'Intel Core i7-1165G7',
                'ram': '16GB LPDDR4X',
                'storage': '512GB NVMe SSD',
                'graphics_card': 'Intel Iris Xe Graphics',
            },
            {
                'name': 'ASUS ROG Strix G15',
                'description': 'Laptop gaming de alto rendimiento para gamers exigentes',
                'price': Decimal('1799.99'),
                'stock': 5,
                'brand': 'ASUS',
                'processor': 'AMD Ryzen 9 5900HX',
                'ram': '32GB DDR4',
                'storage': '1TB NVMe SSD',
                'graphics_card': 'NVIDIA GeForce RTX 3070',
            },
            {
                'name': 'Apple MacBook Air M2',
                'description': 'Ultraportátil con el revolucionario chip M2 de Apple',
                'price': Decimal('1199.99'),
                'stock': 12,
                'brand': 'Apple',
                'processor': 'Apple M2 8-core',
                'ram': '8GB Unified Memory',
                'storage': '256GB SSD',
                'graphics_card': 'Apple M2 GPU 8-core',
            },
            {
                'name': 'Acer Aspire 5',
                'description': 'Laptop versátil para uso diario y trabajo',
                'price': Decimal('549.99'),
                'stock': 20,
                'brand': 'Acer',
                'processor': 'Intel Core i5-1135G7',
                'ram': '8GB DDR4',
                'storage': '512GB NVMe SSD',
                'graphics_card': 'Intel Iris Xe Graphics',
            },
            {
                'name': 'MSI Prestige 14',
                'description': 'Laptop para creadores de contenido con pantalla de alta calidad',
                'price': Decimal('1099.99'),
                'stock': 7,
                'brand': 'MSI',
                'processor': 'Intel Core i7-1185G7',
                'ram': '16GB LPDDR4X',
                'storage': '512GB NVMe SSD',
                'graphics_card': 'Intel Iris Xe Graphics',
            },
            {
                'name': 'Razer Blade 15',
                'description': 'Gaming laptop premium con diseño elegante',
                'price': Decimal('2299.99'),
                'stock': 4,
                'brand': 'Razer',
                'processor': 'Intel Core i7-11800H',
                'ram': '16GB DDR4',
                'storage': '1TB NVMe SSD',
                'graphics_card': 'NVIDIA GeForce RTX 3080',
            },
        ]

        created_count = 0
        for article_data in articles_data:
            article, created = Article.objects.get_or_create(
                name=article_data['name'],
                defaults=article_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Creado: {article.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'- Ya existe: {article.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n¡Completado! Se crearon {created_count} artículos nuevos.'
            )
        )

        # Create a test user if it doesn't exist
        if not User.objects.filter(username='testuser').exists():
            User.objects.create_user(
                username='testuser',
                email='test@example.com',
                password='testpass123'
            )
            self.stdout.write(
                self.style.SUCCESS('\n✓ Usuario de prueba creado:')
            )
            self.stdout.write('  Username: testuser')
            self.stdout.write('  Password: testpass123')
        else:
            self.stdout.write(
                self.style.WARNING('\n- Usuario de prueba ya existe')
            )
