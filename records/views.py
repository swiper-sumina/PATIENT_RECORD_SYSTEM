from django.shortcuts import render
from .models import Patient


def home(request):
    return render(request, 'home.html')

def check_records(request):
    patients = Patient.objects.all()
    return render(request, 'check_records.html', {'patients': patients})
