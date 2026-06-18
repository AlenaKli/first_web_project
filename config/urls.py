from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from pages.views import (
    HomeView, BookDetailView, BookCreateView, BookUpdateView, BookDeleteView,
    about, contact, add_comment, RegisterView, tag_books
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/register/', RegisterView.as_view(), name='register'),
    path('', HomeView.as_view(), name='home'),
    path('about/', about, name='about'),
    path('book/<int:pk>/', BookDetailView.as_view(), name='book_detail'),
    path('contact/', contact, name='contact'),
    path('book/create/', BookCreateView.as_view(), name='book_create'),
    path('book/<int:pk>/edit/', BookUpdateView.as_view(), name='book_update'),
    path('book/<int:pk>/delete/', BookDeleteView.as_view(), name='book_delete'),
    path('tag/<str:tag_slug>/', tag_books, name='tag_books'),
    path('book/<int:pk>/comment/', add_comment, name='add_comment'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)