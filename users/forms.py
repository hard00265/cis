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
    def __init__(self, request=..., *args, **kwargs):
        super().__init__(request, *args, **kwargs)

        for field in self.fields.values():
            if field.widget.attrs.get("name") == "password":
                field.widget.attrs.update({"type": "password"})


class UserAdminCreateForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=False)
    last_name = forms.CharField(max_length=30, required=False)
    role = forms.ChoiceField(choices=Doctor.Role.choices, initial=Doctor.Role.RECEPTIONIST)


    class Meta:
        model = User
        fields = ["username", "email", "first_name", "last_name"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})

    def save(self, commit=True):
        user = super().save(commit=commit)
        role = self.cleaned_data.get("role")
        profile = getattr(user, "doctor_profile", None)
        if profile:
            profile.role = role
            profile.name = f"{user.first_name} {user.last_name}".strip() or user.username
            profile.save()
        return user


class UserAdminChangeForm(forms.ModelForm):
    role = forms.ChoiceField(choices=Doctor.Role.choices)

    class Meta:
        model = User
        fields = ["username", "email", "first_name", "last_name", "is_active"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and hasattr(self.instance, "doctor_profile"):
            self.fields["role"].initial = self.instance.doctor_profile.role
        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})

    def save(self, commit=True):
        user = super().save(commit=commit)
        role = self.cleaned_data.get("role")
        profile = getattr(user, "doctor_profile", None)
        if profile:
            profile.role = role
            profile.name = f"{user.first_name} {user.last_name}".strip() or user.username
            profile.save()
        return user

