from django.contrib import admin
from .models import Prescription, Bill

admin.site.register(Prescription)
admin.site.register(Bill)