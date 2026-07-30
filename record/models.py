from django.db import models
from django.utils import timezone

from patients.models import Patient
from users.models import Doctor


class Record(models.Model):
    diagnoses = models.CharField(max_length=200)
    treatment = models.CharField(max_length=300)
    patient = models.ForeignKey(Patient, models.CASCADE, related_name="medical_records")
    doctor = models.ForeignKey(Doctor, models.CASCADE, related_name="medical_records")
    visit_date = models.DateField(default=timezone.localdate)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.first_name} {self.patient.last_name} - {self.visit_date}"

