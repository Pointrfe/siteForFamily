from django.shortcuts import render
from django.http import HttpResponse

def index(request)->any:
    context = {
        'title':'Home - Главная страница',
        'content':"Магазин мебели Home",
    }
    return render(request,'main/index.html',context)
def about(request)->any:
    context = {
        'title':'Информация',
        'content':'О нас',
        'text_on_page':'Сайт был создан в 2025 году'
    }
    return render(request,'main/about.html',context)
