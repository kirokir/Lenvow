from .models import SiteConfiguration, Service

def global_context(request):
    """
    Provides site-wide context variables to all templates.
    """
    return {
        'site_config': SiteConfiguration.load(),
        'services': Service.objects.all(),
    }