from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def productos(request):
    return render(request, "productos.html")