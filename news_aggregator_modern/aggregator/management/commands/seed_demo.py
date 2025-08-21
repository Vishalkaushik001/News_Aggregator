
from django.core.management.base import BaseCommand
from aggregator.models import Source, Article, Category
from django.utils import timezone

class Command(BaseCommand):
    help = "Seed demo categories, sources and articles"

    def handle(self, *args, **options):
        sources = [
            {'slug':'techcrunch','name':'TechCrunch','homepage':'https://techcrunch.com'},
            {'slug':'theverge','name':'The Verge','homepage':'https://theverge.com'},
            {'slug':'bbc','name':'BBC','homepage':'https://www.bbc.com'},
        ]
        for s in sources:
            Source.objects.get_or_create(slug=s['slug'], defaults={'name':s['name'],'homepage':s['homepage']})

        # Demo articles
        s1 = Source.objects.filter(slug='techcrunch').first()
        s2 = Source.objects.filter(slug='theverge').first()
        now = timezone.now()
        Article.objects.get_or_create(url='https://example.com/demo-1', defaults={
            'title':'Demo: Tech advances in 2025','summary':'A demo summary about tech.','published_at':now,'source':s1,'category':Category.TECHNOLOGY
        })
        Article.objects.get_or_create(url='https://example.com/demo-2', defaults={
            'title':'Demo: Sports highlights','summary':'Short sports summary.','published_at':now,'source':s2,'category':Category.SPORTS
        })
        self.stdout.write(self.style.SUCCESS('Seeded demo data'))
