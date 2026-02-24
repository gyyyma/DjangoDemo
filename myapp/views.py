from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Мой первый Django сайт!</h1><p>Приложение myapp успешно работает!</p>")