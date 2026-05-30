from django import forms

from .models import Prescription
from .models import Bill


class PrescriptionForm(forms.ModelForm):

    class Meta:

        model = Prescription

        fields = [

            'appointment',
            'diagnosis',
            'medicines',
            'dosage',
            'notes',
            'follow_up_date'

        ]

        widgets = {

            'appointment': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'diagnosis': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3
                }
            ),

            'medicines': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3
                }
            ),

            'dosage': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 2
                }
            ),

            'notes': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 2
                }
            ),

            'follow_up_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),

        }


class BillForm(forms.ModelForm):

    class Meta:

        model = Bill

        fields = [

            'consultation_fee',
            'medicine_charges',
            'other_charges',
            'payment_status',
            'payment_date'

        ]

        widgets = {

            'consultation_fee': forms.NumberInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'medicine_charges': forms.NumberInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'other_charges': forms.NumberInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'payment_status': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'payment_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            )

        }