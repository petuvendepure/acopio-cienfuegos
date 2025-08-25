from django.contrib import admin
from .models import News

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'published_date', 'is_published']
    list_filter = ['published_date', 'is_published']
    search_fields = ['title', 'content']
    list_editable = ['is_published']