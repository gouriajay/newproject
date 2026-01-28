from django.shortcuts import render

def home(request):
    return render(request, 'newapp/home.html')

def about(request):
    return render(request, 'newapp/about.html')
