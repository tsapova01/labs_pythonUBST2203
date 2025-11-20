from django.shortcuts import render
from .models import Article

def archive(request):
    all_articles = Article.objects.all()
    context = {"posts": all_articles}
    
    return render(request, 'archive.html', context)