from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.all_test, name='all_test_app'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# this us urls.py of app, like we see in diagra,, req go to specific urls.py from main (project's url.py)
# here project's urls.py will send any if it send req of /test based. so here path ('') means /test from user if i add here like...
# path('', views.all_test, name='all_test_app'),
