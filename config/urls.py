from django.contrib import admin
from django.urls import path
from pages.views import index, about, book_detail   # добавляем book_detail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='home'),
    path('about/', about, name='about'),
    path('book/<int:pk>/', book_detail, name='book_detail'),  # новый маршрут
]