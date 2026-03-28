# celery_demo/__init__.py
# This ensures the Celery app is loaded when Django starts.
# Without this, @shared_task in tasks.py won't work correctly.

from .celery import app as celery_app

__all__ = ('celery_app',)