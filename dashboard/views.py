from django.shortcuts import render

from doctors.models import Doctor
from appointments.models import Appointment
from prescriptions.models import Prescription
from prescriptions.models import Bill
from reports.models import PatientReport


def admin_dashboard(request):

    context = {

        'doctor_count': Doctor.objects.count(),

        'appointment_count': Appointment.objects.count(),

        'prescription_count': Prescription.objects.count(),

        'bill_count': Bill.objects.count(),

        'report_count': PatientReport.objects.count(),

        'appointments': Appointment.objects.all().order_by('-id'),

        'prescriptions': Prescription.objects.all().order_by('-id'),

        'bills': Bill.objects.all().order_by('-id'),

    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )