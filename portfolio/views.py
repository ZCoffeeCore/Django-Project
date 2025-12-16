from django.shortcuts import render
from .models import Proyect

def portfolio(request):
    projects = Proyect.objects.all()
    
    return render(request, "portfolio/portfolio.html", {'projects':projects})