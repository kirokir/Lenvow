from django.apps import AppConfig

# This is the complete and correct file.
# Its only purpose is to define the configuration for the 'core' app.

class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "core"