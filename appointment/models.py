from django.db import models
from django.utils import timezone

from patients.models import Patient

from users.models import Doctor

class Appointment(models.Model):
    date = models.DateField(default=timezone.localdate)
    time = models.TimeField(default=timezone.localtime)
    status = models.CharField(default="pending")
    patient = models.ForeignKey(Patient, models.CASCADE)
    doctor = models.ForeignKey(Doctor, models.CASCADE)

    def schedule(self):
        pass

    def cancel(self):
        pass

    def reschedule(self):
        pass  
