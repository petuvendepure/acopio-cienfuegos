from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Administrador'),
        ('comunicador', 'Comunicador'),
        ('usuario', 'Usuario'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='usuario')
    phone = models.CharField(max_length=15, blank=True)
    
    # Agregar related_name personalizados para evitar conflictos
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to. A user will get all permissions granted to each of their groups.',
        related_name="customuser_set",
        related_query_name="customuser",
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name="customuser_permissions_set",
        related_query_name="customuser_permissions",
    )
    
    def is_admin(self):
        return self.role == 'admin'
    
    def is_comunicador(self):
        return self.role == 'comunicador'
    
    def get_role_display(self):
        """Método personalizado para obtener el valor display del role"""
        return dict(self.ROLE_CHOICES).get(self.role, self.role)
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"