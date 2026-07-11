from django.db import models

class Appointment(models.Model):
    date = models.DateField
    time = models.TimeField
    status = models.CharField

    def schedule(self):
        pass

    def cancel(self):
        pass

    def reschedule(self):
        pass  
