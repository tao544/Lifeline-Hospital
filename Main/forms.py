from django import forms
from .models import Contact
from .models import Appointment


class ContactForm(forms.ModelForm):
    class Meta:
        model= Contact
        fields= ['name', 'email', 'subject', 'message']


class AppointmentForm(forms.ModelForm):
    class Meta:
        model= Appointment
        fields=['name', 'email', 'phone', 'department', 'doctor', 'date','message']
       
