from django import forms
from django.utils import timezone
from .models import ServiceRequest


class ServiceRequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = [
            'service', 'description', 'property_type',
            'address', 'area_city',
            'preferred_date', 'preferred_time', 'urgency',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'preferred_date': forms.DateInput(attrs={'type': 'date'}),
            'preferred_time': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean_preferred_date(self):
        preferred_date = self.cleaned_data.get('preferred_date')
        if preferred_date and preferred_date < timezone.localdate():
            raise forms.ValidationError('Preferred date cannot be in the past.')
        return preferred_date


class AppointmentConfirmForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['confirmed_date', 'confirmed_time', 'appointment_note']
        widgets = {
            'confirmed_date': forms.DateInput(attrs={'type': 'date'}),
            'confirmed_time': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean_confirmed_date(self):
        confirmed_date = self.cleaned_data.get('confirmed_date')
        if confirmed_date and confirmed_date < timezone.localdate():
            raise forms.ValidationError('Confirmed date cannot be in the past.')
        return confirmed_date