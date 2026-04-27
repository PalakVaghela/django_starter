from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_test, name='all_test_app'),
]

# this us urls.py of app, like we see in diagra,, req go to specific urls.py from main (project's url.py)
# here project's urls.py will send any if it send req of /test based. so here path ('') means /test from user if i add here like...
# path('', views.all_test, name='all_test_app'),
