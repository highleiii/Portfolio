from django.shortcuts import render
from .models import Project

def home(request):
    return render(request, 'main/home.html')

def about(request):
    return render(request, 'main/about.html')

def skills(request):
    return render(request, 'main/skills.html')

def education(request):
    return render(request, 'main/education.html')

def contact(request):
    return render(request, 'main/contact.html')

def projects(request):
    projects = Project.objects.all()
    return render(request, 'main/projects.html', {'projects': projects})