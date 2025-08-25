from django.contrib import admin
from .models import Branch

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'phone', 'is_mipyme']
    list_filter = ['is_mipyme']
    search_fields = ['name', 'address']