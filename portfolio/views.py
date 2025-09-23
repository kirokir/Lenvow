from django.shortcuts import render, get_object_or_404
from .models import PortfolioProject
import markdown

def portfolio_list_view(request):
    projects = PortfolioProject.objects.all()
    context = {
        'projects': projects,
    }
    return render(request, 'portfolio/portfolio_all.html', context)

def portfolio_detail_view(request, slug):
    project = get_object_or_404(PortfolioProject, slug=slug)
    # Convert Markdown description to HTML
    project.description_html = markdown.markdown(project.description)
    context = {
        'project': project,
    }
    return render(request, 'portfolio/portfolio_detail.html', context)