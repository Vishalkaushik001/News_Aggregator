
from django.core.management.base import BaseCommand
from aggregator.newsapi import fetch_news
from aggregator.models import Source, Article, Category
from django.utils import timezone
from dateutil import parser as dateparser

class Command(BaseCommand):
    help = "Import top headlines from NewsAPI into local DB (for caching). Usage: --category technology"

    def add_arguments(self, parser):
        parser.add_argument('--category', type=str, default=None)
        parser.add_argument('--q', type=str, default=None)

    def handle(self, *args, **opts):
        try:
            articles = fetch_news(category=opts['category'], q=opts['q'], page_size=30)
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'API fetch failed: {e}'))
            return
        count = 0
        for a in articles:
            src_name = a.get('source_name') or 'NewsAPI'
            src_slug = src_name.lower().replace(' ','-')[:50]
            src, _ = Source.objects.get_or_create(slug=src_slug, defaults={'name':src_name})
            published_at = a.get('published_at') or None
            Article.objects.get_or_create(url=a['url'], defaults={
                'title': a['title'],
                'summary': a.get('summary',''),
                'published_at': published_at,
                'source': src,
                'category': a.get('category','general')
            })
            count += 1
        self.stdout.write(self.style.SUCCESS(f'Imported {count} articles'))
