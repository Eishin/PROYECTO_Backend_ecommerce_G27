from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'brand',
        'price',
        'stock',
        'is_active',
        'created_at'
    ]
    list_filter = [
        'brand',
        'is_active',
        'created_at'
    ]
    search_fields = [
        'name',
        'brand',
        'description',
        'processor'
    ]
    list_editable = ['is_active']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('name', 'description', 'brand', 'is_active')
        }),
        ('Precio e Inventario', {
            'fields': ('price', 'stock')
        }),
        ('Especificaciones Técnicas', {
            'fields': ('processor', 'ram', 'storage', 'graphics_card')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
