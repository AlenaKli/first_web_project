from django.shortcuts import render, get_object_or_404
from .models import Book

def index(request):
    books = Book.objects.all()
    context = {'books': books, 'welcome_text': 'Добро пожаловать на наш лучший сайт!'}
    return render(request, 'pages/index.html', context)

def about(request):
    return render(request, 'pages/about.html')

def book_detail(request, pk):
    # get_object_or_404 — пытается найти книгу по pk.
    # Если не найдёт — автоматически вернёт ошибку 404 (страница не найдена)
    book = get_object_or_404(Book, pk=pk)
    context = {'book': book}
    return render(request, 'pages/detail.html', context)