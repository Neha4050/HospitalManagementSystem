from django import forms
from .models import Appointment
from datetime import date


class AppointmentForm(forms.ModelForm):

    class Meta:

        model = Appointment

        fields = [

            'patient_name',

            'patient_id',

            'doctor',

            'appointment_date',

            'appointment_time',

            'symptoms',

            'status'
        ]

        widgets = {

            'patient_name': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'patient_id': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'doctor': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'appointment_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),

            'appointment_time': forms.TimeInput(
                attrs={
                    'type': 'time',
                    'class': 'form-control'
                }
            ),

            'symptoms': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4
                }
            ),

            'status': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),
        }

    def clean_appointment_date(self):

        appointment_date = self.cleaned_data[
            'appointment_date'
        ]

        if appointment_date < date.today():

            raise forms.ValidationError(
                'Past dates are not allowed'
            )

        return appointment_date