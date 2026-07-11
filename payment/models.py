from django.db import models

class Payment(models.Model):
    bill_cost =models.FloatField
    payment_date = models.DateField
    method = models.CharField

def process_payment(self):
    pass

def print_receipt(self):
    pass

class bill(models.Model):
    bill_date = models.DateField
    set_amount = models.FloatField
    status = models.CharField

def generate_bill(self):
    pass

def calculate_total(self):
    pass

        
    
