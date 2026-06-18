from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .models import Book, Tag, Comment
from .forms import FeedbackForm, BookForm, CommentForm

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
    comments = book.comments.all().order_by('-created_at')
    form = CommentForm()
    context = {
        'book': book,
        'comments': comments,
        'comment_form': form,
    }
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
            messages.success(request, 'Ваше сообщение отправлено!')
            return redirect('home')
        else:
            messages.error(request, 'Ошибка в форме. Проверьте данные.')
    else:
        form = FeedbackForm()
    return render(request, 'pages/contact.html', {'form': form})

@login_required
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.author = request.user
            book.save()
            form.save_m2m()
            messages.success(request, 'Книга успешно создана!')
            return redirect('book_detail', pk=book.pk)
        else:
            messages.error(request, 'Ошибка при создании книги. Проверьте поля.')
    else:
        form = BookForm()
    return render(request, 'pages/book_form.html', {
        'form': form,
        'title': 'Добавление новой книги',
    })

@login_required
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Книга успешно обновлена!')
            return redirect('book_detail', pk=book.pk)
        else:
            messages.error(request, 'Ошибка при обновлении книги. Проверьте поля.')
    else:
        form = BookForm(instance=book)
    return render(request, 'pages/book_form.html', {
        'form': form,
        'title': 'Редактирование книги',
    })

@login_required
def add_comment(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.book = book
            comment.author = request.user
            comment.save()
            messages.success(request, 'Ваш комментарий добавлен!')
        else:
            messages.error(request, 'Ошибка при отправке комментария.')
    return redirect('book_detail', pk=book.pk)

# Регистрация
class RegisterView(CreateView):
    template_name = 'registration/register.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Регистрация прошла успешно! Теперь войдите.')
        return response

# Бонус: фильтрация по тегам
def tag_books(request, tag_slug):
    tag = get_object_or_404(Tag, name=tag_slug)
    books = tag.books.all()
    context = {'books': books, 'tag': tag}
    return render(request, 'pages/tag_books.html', context)