from django.shortcuts import render, redirect
from django.contrib import messages
from services.models import Service
from projects.models import Project
from .models import SiteSettings, WhyChooseReason, HowItWorksStep
from .forms import ContactForm


def home(request):
    services = Service.objects.filter(is_active=True)[:6]
    featured_projects = Project.objects.filter(is_featured=True)[:3]
    site_settings = SiteSettings.objects.first()
    reasons = WhyChooseReason.objects.all()
    steps = HowItWorksStep.objects.all()
    context = {
        'services': services,
        'featured_projects': featured_projects,
        'site_settings': site_settings,
        'reasons': reasons,
        'steps': steps,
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
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Thank you. Your message has been sent and we will get back to you soon.'
            )
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})