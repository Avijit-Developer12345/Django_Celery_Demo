# core/tasks.py
# All background tasks live here.
# The @shared_task decorator registers this function with Celery.

# core/tasks.py
 
import time
from celery import shared_task
 
 
@shared_task
def send_email_task(email_address):
    """
    Simulates sending an email in the background.
    Runs inside the Celery Worker — NOT in Django.
    """
    print(f"[Task Started] Preparing to send email to {email_address}")
 
    # Simulate sending delay (watch this in Celery terminal)
    time.sleep(5)
 
    print(f"[Task Done]    Email successfully sent to {email_address}")
    return f"Email sent to {email_address}"