
# celery_demo/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Include all URL patterns from the core app
    path('', include('core.urls')),
]