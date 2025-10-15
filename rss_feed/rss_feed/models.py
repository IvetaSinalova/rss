from django.db import models

class NewsSource(models.Model):
    name = models.CharField(max_length=100, unique= True)
    rss_url = models.URLField(max_length=1000, unique= True)
    active = models.BooleanField(default = True)
    
    def __str__(self):
        return self.name
    
class Article(models.Model):
    source = models.ForeignKey(NewsSource, on_delete= models.CASCADE)
    title = models.CharField(max_length=100)
    link = models.URLField(max_length = 1000, unique = True)
    published = models.DateTimeField(null=True, blank=True)
    summary = models.TextField()
    
    def __str__(self):
        return f"{self.title} - {self.source}"

class Digest(models.Model):
    name = models.CharField(max_length=100, unique= True)
    created_at = models.DateTimeField(auto_now_add=True)
    articles = models.ManyToManyField(Article, through='DigestArticle')
    
    def __str__(self):
        return self.name

class DigestArticle(models.Model):
    article = models.ForeignKey(Article, on_delete= models.CASCADE)
    digest = models.ForeignKey(Digest, on_delete= models.CASCADE)
    
    
    
    
    