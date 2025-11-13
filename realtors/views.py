from django.shortcuts import render

# Create your views here.
# realers/views.py
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')  # Replace with your actual template
def index(request):
    return render(request, 'index.html')  # Replace with your actual template
def about(request):
    return render(request, 'about.html')  # Replace with your actual template

