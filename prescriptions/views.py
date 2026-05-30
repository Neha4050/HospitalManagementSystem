from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib import messages

from .forms import PrescriptionForm
from .forms import BillForm

from .models import Prescription
from .models import Bill

import uuid

from django.http import HttpResponse
from reportlab.pdfgen import canvas


def create_prescription(request):

    if request.method == 'POST':

        form = PrescriptionForm(request.POST)

        if form.is_valid():

            appointment = form.cleaned_data['appointment']

            if Prescription.objects.filter(
                appointment=appointment
            ).exists():

                messages.error(
                    request,
                    "Prescription already exists for this appointment."
                )

                return redirect('prescription_list')

            form.save()

            messages.success(
                request,
                "Prescription Created Successfully"
            )

            return redirect('prescription_list')

    else:

        form = PrescriptionForm()

    return render(
        request,
        'prescriptions/create.html',
        {
            'form': form
        }
    )


def prescription_list(request):

    prescriptions = Prescription.objects.all()

    return render(
        request,
        'prescriptions/list.html',
        {
            'prescriptions': prescriptions
        }
    )


def create_bill(request, prescription_id):

    prescription = get_object_or_404(
        Prescription,
        id=prescription_id
    )

    if Bill.objects.filter(
        prescription=prescription
    ).exists():

        messages.warning(
            request,
            "Bill already exists for this Prescription."
        )

        return redirect('bill_list')

    if request.method == 'POST':

        form = BillForm(request.POST)

        if form.is_valid():

            bill = form.save(commit=False)

            bill.prescription = prescription

            bill.invoice_number = (
                "INV-" +
                str(uuid.uuid4())[:8]
            )

            bill.save()

            messages.success(
                request,
                "Bill Generated Successfully"
            )

            return redirect('bill_list')

    else:

        form = BillForm()

    return render(
        request,
        'prescriptions/bill_form.html',
        {
            'form': form,
            'prescription': prescription
        }
    )


def bill_list(request):

    bills = Bill.objects.all()

    return render(
        request,
        'prescriptions/bills.html',
        {
            'bills': bills
        }
    )


def invoice_pdf(request, bill_id):

    bill = get_object_or_404(
        Bill,
        id=bill_id
    )

    response = HttpResponse(
        content_type='application/pdf'
    )

    response[
        'Content-Disposition'
    ] = f'attachment; filename="Invoice_{bill.invoice_number}.pdf"'

    pdf = canvas.Canvas(response)

    pdf.setTitle(
        "Hospital Invoice"
    )

    pdf.drawString(
        200,
        800,
        "HOSPITAL INVOICE"
    )

    pdf.drawString(
        50,
        750,
        f"Invoice No: {bill.invoice_number}"
    )

    pdf.drawString(
        50,
        720,
        f"Patient: {bill.prescription.appointment.patient_name}"
    )

    pdf.drawString(
        50,
        690,
        f"Doctor: {bill.prescription.appointment.doctor.doctor_name}"
    )

    pdf.drawString(
        50,
        660,
        f"Consultation Fee: ₹ {bill.consultation_fee}"
    )

    pdf.drawString(
        50,
        630,
        f"Medicine Charges: ₹ {bill.medicine_charges}"
    )

    pdf.drawString(
        50,
        600,
        f"Other Charges: ₹ {bill.other_charges}"
    )

    pdf.drawString(
        50,
        570,
        f"Total Amount: ₹ {bill.total_amount}"
    )

    pdf.drawString(
        50,
        540,
        f"Payment Status: {bill.payment_status}"
    )

    pdf.drawString(
        50,
        510,
        f"Payment Date: {bill.payment_date}"
    )

    pdf.drawString(
        50,
        460,
        "Thank You For Visiting"
    )

    pdf.save()

    return response


def delete_bill(request, bill_id):

    bill = get_object_or_404(
        Bill,
        id=bill_id
    )

    bill.delete()

    messages.success(
        request,
        "Bill deleted successfully."
    )

    return redirect('bill_list')