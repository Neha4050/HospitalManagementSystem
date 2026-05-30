from django.shortcuts import render, redirect
from .forms import PatientReportForm
from .models import PatientReport


def upload_report(request):

    if request.method == 'POST':

        form = PatientReportForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect(
                'report_list'
            )

    else:

        form = PatientReportForm()

    return render(
        request,
        'reports/upload.html',
        {
            'form': form
        }
    )


def report_list(request):

    reports = PatientReport.objects.all()

    patient = request.GET.get(
        'patient'
    )

    if patient:

        reports = reports.filter(
            appointment__patient_name__icontains=patient
        )

    return render(
        request,
        'reports/list.html',
        {
            'reports': reports
        }
    )