from django.contrib import admin
from .models import CompanyInfo

@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email']
    def has_add_permission(self, request):
        # Solo permitir un registro de información de la empresa
        if self.model.objects.count() >= 1:
            return False
        return super().has_add_permission(request)