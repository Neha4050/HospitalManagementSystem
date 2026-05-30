from django.urls import path

from . import views


urlpatterns = [

    path(
        '',
        views.doctor_dashboard,
        name='doctor_dashboard'
    ),

    path(
        'add/',
        views.doctor_add,
        name='doctor_add'
    ),

    path(
        'list/',
        views.doctor_list,
        name='doctor_list'
    ),

    path(
        'edit/<int:id>/',
        views.doctor_edit,
        name='doctor_edit'
    ),

    path(
        'delete/<int:id>/',
        views.doctor_delete,
        name='doctor_delete'
    ),
]