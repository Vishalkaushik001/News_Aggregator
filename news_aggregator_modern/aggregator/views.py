
from django.shortcuts import render
from django.http import JsonResponse
from .models import Article, Source, Category
from .newsapi import fetch_news
from django.utils import timezone
import traceback

CATEGORIES =  list(Category.choices)

def home(request):
    q = request.GET.get('q','').strip()
    category = request.GET.get('category','').strip() or 'general'
    use_api = request.GET.get('live','1') != '0'  # ?live=0 disables API
    articles = []
    error = None

    if use_api:
        try:
            articles_data = fetch_news(category=(category if category!='general' else None), q=q or None, page_size=30)
            # don't store every time; just render. Convert to objects for template use
            for a in articles_data:
                articles.append({
                    'title': a['title'],
                    'url': a['url'],
                    'summary': a['summary'],
                    'published_at': a['published_at'],
                    'source_name': a['source_name'] or 'NewsAPI',
                    'category': a.get('category','general')
                })
        except Exception as e:
            error = str(e)[:200]
            # fallback to DB
    if not articles:
        qs = Article.objects.all().order_by('-published_at','-created_at')
        if category and category!='general':
            qs = qs.filter(category=category)
        if q:
            qs = qs.filter(title__icontains=q)
        qs = qs[:50]
        for a in qs:
            articles.append({
                'title': a.title,
                'url': a.url,
                'summary': a.summary,
                'published_at': a.published_at,
                'source_name': a.source.name if a.source else '',
                'category': a.category
            })
    return render(request, 'modern/home.html', {'articles': articles, 'q': q, 'category': category, 'categories': CATEGORIES, 'error': error})

def api_articles(request):
    qs = Article.objects.all().order_by('-published_at','-created_at')[:100]
    data = []
    for a in qs:
        data.append({'title': a.title, 'url': a.url, 'summary': a.summary or '', 'source': a.source.name if a.source else None, 'published_at': a.published_at.isoformat() if a.published_at else None})
    return JsonResponse({'count': len(data), 'results': data})

def about(request):
    return render(request, 'modern/about.html')
