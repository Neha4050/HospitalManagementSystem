from django.db import models
from appointments.models import Appointment


class Prescription(models.Model):

    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE
    )

    diagnosis = models.TextField()

    medicines = models.TextField()

    dosage = models.TextField()

    notes = models.TextField(
        blank=True,
        null=True
    )

    follow_up_date = models.DateField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.appointment.patient_name


class Bill(models.Model):

    PAYMENT_CHOICES = (
        ('PAID', 'Paid'),
        ('UNPAID', 'Unpaid')
    )

    prescription = models.OneToOneField(
        Prescription,
        on_delete=models.CASCADE
    )

    invoice_number = models.CharField(
        max_length=30,
        unique=True
    )

    consultation_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    medicine_charges = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    other_charges = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES,
        default='UNPAID'
    )

    payment_date = models.DateField(
        null=True,
        blank=True
    )

    def save(self, *args, **kwargs):

        self.total_amount = (
            self.consultation_fee +
            self.medicine_charges +
            self.other_charges
        )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.invoice_number