from django import forms

from .models import Record


class RecordForm(forms.ModelForm):
    class Meta:
        model = Record
        fields = ["patient", "doctor", "visit_date", "diagnoses", "treatment"]
        widgets = {
            "visit_date": forms.DateInput(attrs={"type": "date"}),
            "diagnoses": forms.TextInput(attrs={"maxlength": 200}),
            "treatment": forms.Textarea(attrs={"rows": 4, "maxlength": 300}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["patient"].label_from_instance = (
            lambda patient: f"{patient.first_name} {patient.last_name}"
        )
        self.fields["doctor"].label_from_instance = lambda doctor: f"Dr. {doctor.name}"
