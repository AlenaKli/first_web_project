from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from .forms import FeedbackForm, BookForm   # добавили BookForm

def index(request):
    books = Book.objects.all()
    context = {
        'books': books,
        'welcome_text': 'Добро пожаловать на наш лучший сайт!'
    }
    return render(request, 'pages/index.html', context)

def about(request):
    return render(request, 'pages/about.html')

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    context = {'book': book}
    return render(request, 'pages/detail.html', context)

def contact(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            cleaned_data = form.cleaned_data
            print("=== НОВОЕ СООБЩЕНИЕ ===")
            print(f"Тема: {cleaned_data['subject']}")
            print(f"Email: {cleaned_data['email']}")
            print(f"Текст: {cleaned_data['text']}")
            print("=========================")
            return redirect('home')
    else:
        form = FeedbackForm()
    return render(request, 'pages/contact.html', {'form': form})

# --- НОВЫЕ ФУНКЦИИ ДЛЯ CRUD ---

def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save()  # сохраняем в БД
            return redirect('book_detail', pk=book.pk)  # переходим на страницу новой книги
    else:
        form = BookForm()
    return render(request, 'pages/book_form.html', {
        'form': form,
        'title': 'Добавление новой книги',
    })

def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)  # важно: instance!
        if form.is_valid():
            form.save()
            return redirect('book_detail', pk=book.pk)
    else:
        form = BookForm(instance=book)  # заполняем форму данными из объекта
    return render(request, 'pages/book_form.html', {
        'form': form,
        'title': 'Редактирование книги',
    })