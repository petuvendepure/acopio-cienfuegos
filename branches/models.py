from django.db import models

class Branch(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    schedule = models.CharField(max_length=100)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    is_mipyme = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    def get_products(self):
        """Retorna todos los productos de esta sucursal"""
        from products.models import Product
        return Product.objects.filter(branch=self)
    
    def get_products_count(self):
        """Retorna la cantidad de productos en esta sucursal"""
        return self.get_products().count()
    
    def get_available_products(self):
        """Retorna solo los productos disponibles"""
        return self.get_products().filter(available=True)
    
    def get_main_product(self):
        """Retorna el producto principal de la sucursal"""
        return self.get_products().filter(is_main=True, available=True).first()
    
    def has_products(self):
        """Verifica si la sucursal tiene productos"""
        return self.get_products().exists()
    
    def has_main_product(self):
        """Verifica si la sucursal tiene un producto principal"""
        return self.get_main_product() is not None