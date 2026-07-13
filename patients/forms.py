from django import forms

from .models import Patient


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ["first_name", "last_name", "gender", "dob", "address"]
        widgets = {
            "dob": forms.DateInput(attrs={"type": "date"}),
        }