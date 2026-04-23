from django.shortcuts import render
from apps.config.models import CompanyInfo,Service
# Create your views here.

def home(request):
    company = CompanyInfo.objects.first()
    services = Service.objects.all()
    return render(request, 'home.html', {
        'company': company,
        'services': services
    })

def about(request):
    return render(request, 'about.html')

def services(request):
    services = Service.objects.all()
    return render(request, 'services.html', {'services': services})

def contacts(request):
    company = CompanyInfo.objects.first()
    return render(request, 'contacts.html', {'company': company})