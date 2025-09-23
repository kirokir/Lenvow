from django.shortcuts import render, redirect
from django.contrib import messages
from .models import (
    HomePageHero, AboutPageContent, TeamMember,
    FAQItem
)
from portfolio.models import PortfolioProject
from agency.models import Testimonial
from .forms import ContactForm

def home_view(request):
    context = {
        'hero_content': HomePageHero.load(),
        'about_content': AboutPageContent.load(),
        'featured_projects': PortfolioProject.objects.all().order_by('-date')[:3],
        'testimonials': Testimonial.objects.all().order_by('-id')[:2],
    }
    return render(request, 'core/home.html', context)

def about_view(request):
    context = {
        'about_content': AboutPageContent.load(),
        'team_members': TeamMember.objects.all(),
    }
    return render(request, 'core/about.html', context)

def faq_view(request):
    context = {
        'faq_items': FAQItem.objects.all(),
    }
    return render(request, 'core/faq.html', context)

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your message has been sent successfully.")
            return redirect('core:contact')
    else:
        form = ContactForm()

    context = {
        'form': form,
    }
    return render(request, 'core/contact.html', context)