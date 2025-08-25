from django.db import models

class CompanyInfo(models.Model):
    name = models.CharField(max_length=100, default="Acopio Cienfuegos")
    description = models.TextField()
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    values = models.TextField(blank=True)
    logo = models.ImageField(upload_to='company/', blank=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Company Info"