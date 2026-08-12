from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')

from django.urls import path, include
