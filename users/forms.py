from django import forms;
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

from .models import Doctor

class DoctorSignupForm(UserCreationForm):
    email = forms.EmailField(required=True)
    specialization = forms.CharField(max_length=100, required=False)
    phone = forms.CharField(max_length=12, required=False)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})

    def save(self, commit =True):
        user = super().save(commit=commit)

        # Doctor is auto-created by the post_save signal - fill it in
        doctor = user.doctor_profile
        doctor.specialization = self.cleaned_data.get("specialization", "")
        doctor.phone = self.cleaned_data["phone"]
        doctor.save()
        return user

class LoginForm(AuthenticationForm):
    def __init__(self, request = ..., *args, **kwargs):
        super().__init__(request, *args, **kwargs)

        for field in self.fields.values():
            if field.widget.attrs.get("name") == "password":
                field.widget.attrs.update({"type": "password"})

