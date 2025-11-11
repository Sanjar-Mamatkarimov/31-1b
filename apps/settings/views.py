from django.shortcuts import render
from  .models import Settings
# Create your views here.

def index(request):
    settings = Settings.objects.first()
    return render(request, 'index.html', {"settings" : settings})
    

def about(request):
    settings = Settings.objects.first()
    return render(request, 'about.html', {"settings" : settings})

def header(request):
    return render(request, "include/header.html")

def contacts(request):
    settings = Settings.objects.first()
    return render(request, "contacts.html", {"settings" : settings} )