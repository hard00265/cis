from django.db import models
from django.utils import timezone

from patients.models import Patient 

class Payment(models.Model):
    bill_cost =models.FloatField(default=0.0)
    payment_date = models.DateField(default=timezone.localdate)
    method = models.CharField(default="mobile_money")

def process_payment(self):
    pass

def print_receipt(self):
    pass

class bill(models.Model):
    bill_date = models.DateField(default=timezone.localdate)
    set_amount = models.FloatField(default=0.0)
    status = models.CharField(default="pending")
    patient = models.ForeignKey(Patient, models.CASCADE)

def generate_bill(self):
    pass

def calculate_total(self):
    pass

        
    
