from django.contrib import admin
from django.urls import path
from pages.views import index, about, book_detail, contact, book_create, book_update

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='home'),
    path('about/', about, name='about'),
    path('book/<int:pk>/', book_detail, name='book_detail'),
    path('contact/', contact, name='contact'),
    path('book/create/', book_create, name='book_create'),
    path('book/<int:pk>/edit/', book_update, name='book_update'),
]