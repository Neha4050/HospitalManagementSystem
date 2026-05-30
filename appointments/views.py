from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Appointment
from .forms import AppointmentForm


@login_required
def book_appointment(request):

    if request.method == 'POST':

        form = AppointmentForm(request.POST)

        if form.is_valid():

            doctor = form.cleaned_data['doctor']

            appointment_date = form.cleaned_data[
                'appointment_date'
            ]

            appointment_time = form.cleaned_data[
                'appointment_time'
            ]

            slot_exists = Appointment.objects.filter(

                doctor=doctor,

                appointment_date=appointment_date,

                appointment_time=appointment_time

            ).exists()

            if slot_exists:

                messages.error(
                    request,
                    "Time Slot Already Booked"
                )

                return redirect(
                    'book_appointment'
                )

            form.save()

            messages.success(
                request,
                "Appointment Booked Successfully"
            )

            return redirect(
                'appointment_history'
            )

    else:

        form = AppointmentForm()

    return render(
        request,
        'appointments/book.html',
        {
            'form': form
        }
    )


@login_required
def appointment_history(request):

    appointments = Appointment.objects.all().order_by(
        '-appointment_date'
    )

    return render(
        request,
        'appointments/history.html',
        {
            'appointments': appointments
        }
    )


@login_required
def appointment_list(request):

    appointments = Appointment.objects.all()

    patient = request.GET.get('patient')

    doctor = request.GET.get('doctor')

    date = request.GET.get('date')

    if patient:

        appointments = appointments.filter(
            patient_name__icontains=patient
        )

    if doctor:

        appointments = appointments.filter(
            doctor__doctor_name__icontains=doctor
        )

    if date:

        appointments = appointments.filter(
            appointment_date=date
        )

    return render(
        request,
        'appointments/list.html',
        {
            'appointments': appointments
        }
    )


@login_required
def update_status(request, id):

    appointment = get_object_or_404(
        Appointment,
        id=id
    )

    status = request.GET.get('status')

    if status:

        appointment.status = status

        appointment.save()

        messages.success(
            request,
            "Appointment Status Updated"
        )

    return redirect(
        'appointment_list'
    )