from django.shortcuts import render
from .models import Book

def index(request):
    books = Book.objects.all()
    context = {
        'books': books,
        'welcome_text': 'Добро пожаловать на наш лучший сайт!'
    }
    return render(request, 'pages/index.html', context)

def about(request):
    return render(request, 'pages/about.html')