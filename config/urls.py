from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from pages.views import (
    index, about, book_detail, contact,
    book_create, book_update, RegisterView, tag_books, add_comment
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/register/', RegisterView.as_view(), name='register'),
    path('', index, name='home'),
    path('about/', about, name='about'),
    path('book/<int:pk>/', book_detail, name='book_detail'),
    path('contact/', contact, name='contact'),
    path('book/create/', book_create, name='book_create'),
    path('book/<int:pk>/edit/', book_update, name='book_update'),
    path('tag/<str:tag_slug>/', tag_books, name='tag_books'),
    path('book/<int:pk>/comment/', add_comment, name='add_comment'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)