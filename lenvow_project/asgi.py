"""
ASGI config for lenvow_project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lenvow_project.settings")

application = get_asgi_application()```

---
### `/workspaces/Lenvow/lenvow_project/urls.py`

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Django Admin Panel
    path("admin/", admin.site.urls),

    # App URLs
    path("", include("core.urls")),
    path("work/", include("portfolio.urls")),
    path("journal/", include("blog.urls")),
]

# This helper is used to serve media files uploaded by users during development.
# It is not suitable for production. In production, your web server (e.g., Nginx)
# should be configured to serve these files.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)