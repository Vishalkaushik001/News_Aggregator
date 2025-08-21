
from django.contrib import admin
from .models import Source, Article

@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ('name','slug','homepage')

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title','source','category','published_at','created_at')
    search_fields = ('title','summary')
    list_filter = ('category','source')
