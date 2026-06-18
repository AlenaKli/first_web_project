from django.contrib import admin
from django.urls import path
from pages.views import index   # импорт

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='home'),   # главная страница
]