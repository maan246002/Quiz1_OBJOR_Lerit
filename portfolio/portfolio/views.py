from django.shortcuts import render

def home(request):
    return render(request, 'homepage.html')

def projects(request):
    return render(request, 'projectspage.html')

def contact(request):
    return render(request, 'contactpage.html')