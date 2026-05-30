from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib import messages

from .models import Doctor
from .forms import DoctorForm


def doctor_dashboard(request):

    total_doctors = Doctor.objects.count()

    return render(
        request,
        'doctors/dashboard.html',
        {
            'total_doctors': total_doctors
        }
    )


def doctor_add(request):

    if request.method == 'POST':

        form = DoctorForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Doctor Added Successfully'
            )

            return redirect(
                'doctor_list'
            )

    else:

        form = DoctorForm()

    return render(
        request,
        'doctors/add_doctor.html',
        {
            'form': form
        }
    )


def doctor_list(request):

    doctors = Doctor.objects.all()

    query = request.GET.get('q')

    if query:

        doctors = doctors.filter(
            doctor_name__icontains=query
        )

    specialization = request.GET.get(
        'specialization'
    )

    if specialization:

        doctors = doctors.filter(
            specialization__icontains=specialization
        )

    return render(
        request,
        'doctors/doctor_list.html',
        {
            'doctors': doctors
        }
    )


def doctor_edit(request, id):

    doctor = get_object_or_404(
        Doctor,
        id=id
    )

    if request.method == 'POST':

        form = DoctorForm(
            request.POST,
            instance=doctor
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Doctor Updated Successfully'
            )

            return redirect(
                'doctor_list'
            )

    else:

        form = DoctorForm(
            instance=doctor
        )

    return render(
        request,
        'doctors/add_doctor.html',
        {
            'form': form
        }
    )


def doctor_delete(request, id):

    doctor = get_object_or_404(
        Doctor,
        id=id
    )

    doctor.delete()

    messages.success(
        request,
        'Doctor Deleted Successfully'
    )

    return redirect(
        'doctor_list'
    )