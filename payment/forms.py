from django import forms

from .models import Payment


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ["patient", "bill_cost", "payment_date", "method", "status"]
        widgets = {
            "payment_date": forms.DateInput(attrs={"type": "date"}),
            "bill_cost": forms.NumberInput(attrs={"min": "0", "step": "0.01"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["patient"].label_from_instance = (
            lambda patient: f"{patient.first_name} {patient.last_name}"
        )

    def clean_bill_cost(self):
        bill_cost = self.cleaned_data["bill_cost"]
        if bill_cost < 0:
            raise forms.ValidationError("Payment amount cannot be negative.")
        return bill_cost
