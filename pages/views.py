from django.shortcuts import render

def index(request):
    context = {
        'welcome_text': 'Добро пожаловать на наш лучший сайт!'
    }
    return render(request, 'pages/index.html', context)

def about(request):
    return render(request, 'pages/about.html')