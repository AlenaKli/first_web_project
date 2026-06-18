from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView as BaseCreateView
from .models import Book, Tag, Comment
from .forms import FeedbackForm, BookForm, CommentForm
from django.contrib.auth.decorators import login_required

# === Главная страница (ListView) ===
class HomeView(ListView):
    model = Book
    template_name = 'pages/index.html'
    context_object_name = 'books'      # чтобы в шаблоне использовалось {{ books }}
    ordering = ['-created_at']         # сначала новые

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['welcome_text'] = 'Добро пожаловать на наш лучший сайт!'
        return context

# === Детальная страница (DetailView) ===
class BookDetailView(DetailView):
    model = Book
    template_name = 'pages/detail.html'
    context_object_name = 'book'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        book = self.get_object()
        context['comments'] = book.comments.all().order_by('-created_at')
        context['comment_form'] = CommentForm()
        return context

# === Создание книги (CreateView) ===
class BookCreateView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'pages/book_form.html'
    success_url = reverse_lazy('home')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Добавление новой книги'
        return context

    def form_valid(self, form):
        form.instance.author = self.request.user   # автоматически проставляем автора
        messages.success(self.request, 'Книга успешно создана!')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Ошибка при создании книги. Проверьте поля.')
        return super().form_invalid(form)

# === Редактирование книги (UpdateView) ===
class BookUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'pages/book_form.html'
    success_url = reverse_lazy('home')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Редактирование книги'
        return context

    def test_func(self):
        obj = self.get_object()
        return obj.author == self.request.user   # только автор может редактировать

    def form_valid(self, form):
        messages.success(self.request, 'Книга успешно обновлена!')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Ошибка при обновлении книги. Проверьте поля.')
        return super().form_invalid(form)

# === Удаление книги (DeleteView) ===
class BookDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Book
    template_name = 'pages/book_confirm_delete.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        obj = self.get_object()
        return obj.author == self.request.user   # только автор может удалить

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Книга успешно удалена!')
        return super().delete(request, *args, **kwargs)

# === Остальные функции (оставляем как есть) ===

def about(request):
    return render(request, 'pages/about.html')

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

# Регистрация (оставляем класс)
class RegisterView(CreateView):
    template_name = 'registration/register.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Регистрация прошла успешно! Теперь войдите.')
        return response

# Бонус: фильтрация по тегам (оставляем функцию)
def tag_books(request, tag_slug):
    tag = get_object_or_404(Tag, name=tag_slug)
    books = tag.books.all()
    context = {'books': books, 'tag': tag}
    return render(request, 'pages/tag_books.html', context)