from django.urls import path
from dota2 import views as main
urlpatterns = [
    path('', main.index, name='index'),
    path('about/',main.about,name='about'),
]