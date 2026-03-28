# core/views.py

from django.shortcuts import render
from django.http import JsonResponse
from .tasks import send_email_task


def home_view(request):
    """
    Serves the beautiful UI page.
    Visit: http://127.0.0.1:8000/
    """
    return render(request, 'core/email_sender.html')


def send_email_view(request):
    """
    Triggered when user clicks Send on the UI.
    Queues the task in Redis via .delay() and returns instantly.
    """
    email = request.GET.get('email', 'user@example.com')

    # .delay() sends task to Redis — does NOT run it here
    task = send_email_task.delay(email)

    # Returns immediately — Celery worker handles the rest
    return JsonResponse({
        'status':  'queued',
        'task_id': task.id,
        'message': f'Email to {email} is being sent in the background!'
    })