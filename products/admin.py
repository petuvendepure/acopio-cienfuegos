from django.contrib import admin
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'category', 'branch', 'is_main', 'available']
    list_filter = ['category', 'branch', 'is_main', 'available']
    search_fields = ['name', 'description']
    list_editable = ['price', 'is_main', 'available']