from django.contrib import admin
from .models import NewsSource, Article, Digest, DigestArticle

# Register your models here.
admin.site.register(NewsSource)
admin.site.register(Article)
admin.site.register(Digest)
admin.site.register(DigestArticle)
