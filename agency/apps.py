from django.apps import AppConfig

class AgencyConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "agency"
    verbose_name = "Agency (Testimonials)" # Optional: Clarifies its purpose in the admin panel