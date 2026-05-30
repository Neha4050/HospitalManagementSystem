from django.urls import path
from . import views

urlpatterns = [

    path(
        'upload/',
        views.upload_report,
        name='upload_report'
    ),

    path(
        'list/',
        views.report_list,
        name='report_list'
    ),

]