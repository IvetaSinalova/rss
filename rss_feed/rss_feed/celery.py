import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rss_feed.settings')

app = Celery('rss_feed')
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()

app.conf.beat_schedule = {
    'fetch-feed-every-hour': {  
        'task': 'rss_feed.tasks.fetch_feed', 
        'schedule': crontab(minute=0),   
    },
}