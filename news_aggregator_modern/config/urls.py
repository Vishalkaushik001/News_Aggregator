
from django.contrib import admin
from django.urls import path
from aggregator import views as agg_views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', agg_views.home, name='home'),
    path('api/articles/', agg_views.api_articles, name='api_articles'),
    path('about/', agg_views.about, name='about'),
]
