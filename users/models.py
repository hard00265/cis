from django.db import models
from django.conf import settings
from django.contrib.auth.models import User

class Doctor(models.Model):
    class Role(models.TextChoices):
        ADMINISTRATOR = "administrator", "Administrator"
        DOCTOR = "doctor", "Doctor"
        RECEPTIONIST = "receptionist", "Receptionist"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="doctor_profile"
    )
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.DOCTOR
    )
    is_active = models.BooleanField(default=True)
    name = models.CharField(max_length=50)
    specialization = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def view_patient(self):
        pass


    def diagnoses(self):
        pass


    def treat_patient(self):
        pass


    def __str__(self):
        return f"Dr. {self.user.get_full_name() or self.user.username} ({self.role})"
