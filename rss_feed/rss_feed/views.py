from django.shortcuts import render, get_object_or_404
from .models import Digest,Article
# Create your views here.

def digests_list(request):
    digests = Digest.objects.all().order_by('-created_at') #-date => newest at the top
    return render(request, 'digests_list.html',{ 'digests': digests})

def articles_list(request, digest_id):
    digest = Digest.objects.get(pk = digest_id)
    articles = digest.articles.all()
    active_articles = articles.filter(source__active=True)
    return render(request, 'articles_list.html',{ 'articles': active_articles, 'digest': digest})

def article_page(request, article_id):
    article = get_object_or_404(Article, pk=article_id)
    print(article)
    return render(request, 'article_page.html',{'article':article})
