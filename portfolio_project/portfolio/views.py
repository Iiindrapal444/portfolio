from django.shortcuts import render, redirect
from .models import Project, Skill, Experience
from .forms import ContactForm
from django.core.mail import send_mail
from django.conf import settings

def index(request):
    featured = Project.objects.filter(featured=True).order_by('-created_at')[:3]
    skills = Skill.objects.order_by('-level')[:10]
    experiences = Experience.objects.order_by('-start_date')[:5]
    projects = Project.objects.order_by('-created_at')[:6]
    return render(request, 'portfolio/index.html', {
        'featured': featured,
        'skills': skills,
        'experiences': experiences,
        'projects': projects,
    })

def projects_list(request):
    projects = Project.objects.order_by('-created_at')
    return render(request, 'portfolio/projects.html', {'projects': projects})

def about(request):
    skills = Skill.objects.order_by('-level')
    experiences = Experience.objects.order_by('-start_date')
    return render(request, 'portfolio/about.html', {'skills': skills, 'experiences': experiences})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            message = form.save()
            # simple email notify (prints to console with EMAIL_BACKEND console)
            subject = f"New contact from {message.name}"
            body = f"From: {message.name} <{message.email}>\n\n{message.message}"
            send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [settings.DEFAULT_FROM_EMAIL], fail_silently=True)
            return redirect('contact')  # or a thank-you page
    else:
        form = ContactForm()
    return render(request, 'portfolio/contact.html', {'form': form})
