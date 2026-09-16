from django.shortcuts import render
from services.models import Service
from projects.models import Project
from .models import SiteSettings, WhyChooseReason


def home(request):
    services = Service.objects.filter(is_active=True)[:6]
    featured_projects = Project.objects.filter(is_featured=True)[:3]
    site_settings = SiteSettings.objects.first()
    reasons = WhyChooseReason.objects.all()
    context = {
        'services': services,
        'featured_projects': featured_projects,
        'site_settings': site_settings,
        'reasons': reasons,
    }
    return render(request, 'home.html', context)


def about(request):
    return render(request, 'about.html')


def services(request):
    all_services = Service.objects.filter(is_active=True)
    context = {'services': all_services}
    return render(request, 'services.html', context)


def projects(request):
    all_projects = Project.objects.all()
    context = {'projects': all_projects}
    return render(request, 'projects.html', context)


def contact(request):
    return render(request, 'contact.html')