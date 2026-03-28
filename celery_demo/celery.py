# celery_demo/celery.py
# This file creates the Celery application instance.

import os
from celery import Celery

# Tell Django which settings file to use
os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'celery_demo.settings'
)

# Create the Celery app — name it after your project
app = Celery('celery_demo')

# Load Celery config from Django's settings.py
# All keys starting with CELERY_ will be used
app.config_from_object('django.conf:settings', namespace='CELERY')

# Auto-discover tasks.py in every installed app
# This means Celery will find core/tasks.py automatically
app.autodiscover_tasks()