from django.db import models
from django.utils import timezone
import uuid

from patients.models import Patient

class Payment(models.Model):
    class Method(models.TextChoices):
        CASH = "cash", "Cash"
        CARD = "card", "Card"
        MOBILE_MONEY = "mobile_money", "Mobile money"
        BANK_TRANSFER = "bank_transfer", "Bank transfer"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        COMPLETED = "completed", "Completed"
        FAILED = "failed", "Failed"
        REFUNDED = "refunded", "Refunded"

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="payments")
    reference_number = models.CharField(max_length=32, unique=True, blank=True)
    bill_cost = models.FloatField(default=0.0)
    payment_date = models.DateField(default=timezone.localdate)
    method = models.CharField(max_length=20, choices=Method.choices, default=Method.MOBILE_MONEY)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.COMPLETED)

    def save(self, *args, **kwargs):
        if not self.reference_number:
            self.reference_number = f"PAY-{uuid.uuid4().hex[:12].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.reference_number or f"Payment #{self.pk}"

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

        
    
