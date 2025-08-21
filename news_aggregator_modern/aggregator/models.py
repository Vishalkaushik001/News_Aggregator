
from django.db import models

class Category(models.TextChoices):
    TECHNOLOGY = 'technology','Technology'
    BUSINESS = 'business','Business'
    SPORTS = 'sports','Sports'
    ENTERTAINMENT = 'entertainment','Entertainment'
    SCIENCE = 'science','Science'
    GENERAL = 'general','General'

class Source(models.Model):
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(unique=True)
    homepage = models.URLField(blank=True, null=True)
    def __str__(self):
        return self.name

class Article(models.Model):
    title = models.CharField(max_length=500)
    url = models.URLField(unique=True)
    summary = models.TextField(blank=True)
    published_at = models.DateTimeField(blank=True, null=True)
    source = models.ForeignKey(Source, on_delete=models.CASCADE, related_name='articles', null=True)
    category = models.CharField(max_length=32, choices=Category.choices, default=Category.GENERAL)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
