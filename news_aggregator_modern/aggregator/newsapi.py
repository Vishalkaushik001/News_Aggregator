
"""Helper to fetch news from NewsAPI.org. Simple wrapper that returns list of articles.
If NEWS_API_KEY is missing or request fails, it raises an exception so caller can fallback to DB.
"""
import os
import requests
from dateutil import parser as dateparser

def fetch_news(category=None, q=None, page_size=30):
    key = os.environ.get('NEWS_API_KEY')
    if not key:
        raise RuntimeError('NEWS_API_KEY not configured')
    url = 'https://newsapi.org/v2/top-headlines'
    params = {'apiKey': key, 'pageSize': page_size, 'country': 'us'}
    if category:
        params['category'] = category
    if q:
        params['q'] = q
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()
    articles = []
    for a in data.get('articles', []):
        published_at = None
        if a.get('publishedAt'):
            try:
                published_at = dateparser.parse(a['publishedAt'])
            except Exception:
                published_at = None
        articles.append({
            'title': a.get('title') or '',
            'url': a.get('url') or '',
            'summary': a.get('description') or '',
            'published_at': published_at,
            'source_name': (a.get('source') or {}).get('name'),
            'category': category or 'general'
        })
    return articles
