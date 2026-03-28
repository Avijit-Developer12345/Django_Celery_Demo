# core/urls.py
# Maps URLs to view functions.

# core/urls.py
 
from django.urls import path
from . import views
 
urlpatterns = [
    path('',             views.home_view,       name='home'),        # UI page
    path('send-email/',  views.send_email_view,  name='send-email'),  # API endpoint
]