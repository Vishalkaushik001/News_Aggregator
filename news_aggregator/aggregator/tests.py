
from django.test import TestCase
from .models import Source, Article

class CreateArticleTest(TestCase):
    def test_create_article(self):
        s = Source.objects.create(name='X', slug='x')
        a = Article.objects.create(title='T', url='https://example.com/test', source=s)
        self.assertIsNotNone(a.pk)
