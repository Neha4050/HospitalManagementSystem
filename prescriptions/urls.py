from django.urls import path
from . import views

urlpatterns = [

    path(
        'create/',
        views.create_prescription,
        name='create_prescription'
    ),

    path(
        'list/',
        views.prescription_list,
        name='prescription_list'
    ),

    path(
        'bill/<int:prescription_id>/',
        views.create_bill,
        name='create_bill'
    ),

    path(
        'bills/',
        views.bill_list,
        name='bill_list'
    ),

    path(
        'invoice/<int:bill_id>/',
        views.invoice_pdf,
        name='invoice_pdf'
    ),

    path(
        'delete-bill/<int:bill_id>/',
        views.delete_bill,
        name='delete_bill'
    ),
]