from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
from django.conf import settings
from django.conf.urls.static import static


def home(request):
    return render(request, 'home.html')


urlpatterns = [

    path(
        '',
        home,
        name='home'
    ),

    path(
        'admin/',
        admin.site.urls
    ),

    path(
        'accounts/',
        include('accounts.urls')
    ),

    path(
        'patients/',
        include('patients.urls')
    ),

    path(
        'doctors/',
        include('doctors.urls')
    ),

    path(
        'appointments/',
        include('appointments.urls')
    ),

    path(
        'prescriptions/',
        include('prescriptions.urls')
    ),

    path(
        'reports/',
        include('reports.urls')
    ),

    path(
    'dashboard/',
    include('dashboard.urls')
    ),

]

# MEDIA FILES
if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )