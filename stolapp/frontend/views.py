from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'frontend/index.html')

def student_home(request):
    return render(request, 'frontend/student_home.html')

def cook_home(request):
    return render(request, 'frontend/cook_home.html')