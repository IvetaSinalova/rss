from celery import shared_task
import feedparser
from .models import NewsSource, Article
from datetime import datetime


@shared_task
def fetch_feed():
    active_sources = NewsSource.objects.filter(active = True)
    all_articles = Article.objects.all()
    for a_source in active_sources:
        fetched = feedparser.parse(a_source.rss_url)
        fetched_articles = fetched.entries
        for fetched_article in fetched_articles:
            if not all_articles.filter(link=fetched_article.link).exists():
                if hasattr(fetched, 'published') and fetched.published:
                    fetched_article_date_format = '%a, %d %b %Y %H:%M:%S %z'
                    datetime_object = datetime.strptime(fetched.published, fetched_article_date_format)
                    formatted_date = datetime_object.strftime('%Y-%m-%d %H:%M:%S') + datetime_object.strftime(' %z')
                    formatted_date = formatted_date[:-2] + ':' + formatted_date[-2:]
                else:
                    formatted_date = None
                print(f"creating new article {fetched_article.title} from {a_source}")
                Article.objects.create(
                        source=a_source, 
                        title = fetched_article.title, 
                        link = fetched_article.link, 
                        published = formatted_date, 
                        summary = fetched_article.summary)

            
            
            
            
            
        
