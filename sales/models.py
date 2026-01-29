from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Article(models.Model):
    name = models.CharField(
        max_length=200,
        verbose_name="Nombre del artículo",
        help_text="Nombre completo del producto"
    )
    description = models.TextField(
        verbose_name="Descripción",
        help_text="Descripción detallada del producto"
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Precio",
        help_text="Precio en dólares (USD)"
    )
    stock = models.IntegerField(
        validators=[MinValueValidator(0)],
        verbose_name="Stock disponible",
        help_text="Cantidad disponible en inventario"
    )
    brand = models.CharField(
        max_length=100,
        verbose_name="Marca",
        help_text="Marca del fabricante (ej: Dell, HP, Lenovo)"
    )
    processor = models.CharField(
        max_length=100,
        verbose_name="Procesador",
        help_text="Especificación del procesador (ej: Intel i7, AMD Ryzen 5)"
    )
    ram = models.CharField(
        max_length=50,
        verbose_name="Memoria RAM",
        help_text="Cantidad de RAM (ej: 8GB, 16GB)"
    )
    storage = models.CharField(
        max_length=100,
        verbose_name="Almacenamiento",
        help_text="Tipo y capacidad de almacenamiento (ej: 512GB SSD, 1TB HDD)"
    )
    graphics_card = models.CharField(
        max_length=100,
        verbose_name="Tarjeta gráfica",
        help_text="Especificación de GPU (ej: NVIDIA GTX 1650, Integrated)",
        blank=True,
        null=True
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Activo",
        help_text="Indica si el artículo está disponible para venta"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de creación"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Última actualización"
    )

    class Meta:
        verbose_name = "Artículo"
        verbose_name_plural = "Artículos"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['brand']),
            models.Index(fields=['is_active']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return f"{self.brand} - {self.name}"

    def is_in_stock(self):
        return self.stock > 0

    def reduce_stock(self, quantity):
        if quantity > self.stock:
            raise ValueError("No hay suficiente stock disponible")
        self.stock -= quantity
        self.save()
