from django.db import models


class Doctor(models.Model):

    doctor_name = models.CharField(
        max_length=100
    )

    email = models.EmailField(
        unique=True
    )

    mobile = models.CharField(
        max_length=15
    )

    specialization = models.CharField(
        max_length=100
    )

    experience = models.IntegerField()

    qualification = models.CharField(
        max_length=200
    )

    consultation_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    address = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.doctor_name